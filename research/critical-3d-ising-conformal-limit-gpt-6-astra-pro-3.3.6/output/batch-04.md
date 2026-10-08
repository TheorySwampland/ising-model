# Batch 04

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch places the bounded allocation source inside the original same-smearing sourced-plus-vacuum current experiment. The complete critical three-dimensional conformal-limit problem remains unresolved.

## Exact same-source current law

Fix a finite free ferromagnetic graph and a nonzero nonnegative source \(w\). Write \(X=\sum_xw_x\sigma_x\), \(C=\langle X^2\rangle\), and
\[
\delta=\frac{3C^2-\langle X^4\rangle}{2C^2}.
\]
Sample the original ordered pair with probability \(w_xw_yG_J(x,y)/C\), an independent source-\(\{x\}\triangle\{y\}\) current and a vacuum current at the original coupling \(J\). Retain the complete union components, including the component of a repeated source mark.

The [current-color proof](../work/current-color-source.md) gives every component an independent fair sign. Its coloring \(q\) has exactly the density \(m=(f+g)/2\) against the original two-replica allocation law \(\mu\). Fixing the marked component's sign to plus or minus gives exactly \(f\mu\) or \(g\mu\). The uncolored current and original marks have not been reweighted.

The general coupling is credited to Hansen, Jiang and Klausen, arXiv:2506.10765v2, Proposition 2.1 in the fixed PDF and Appendix B.2. The manuscript reconstructs the needed integer-current specialization: the labeled-edge incidence kernel contributes \(2^{|N|-|V|+k(N)}\), and the fair coloring cancels its component-count factor. The fixed-pair likelihood is \(G_{H(q),2J}(x,y)/G_J(x,y)\); multiplying by the original pair law cancels precisely one denominator. This attribution and every normalizer were independently audited.

## Information and physical response

After hiding the marks and edges, the unforced coloring satisfies
\[
D(m\mu\Vert\mu)\le\log(2-\delta)\le\log2,\qquad
\mathbb E_\mu m^k\le k!,\qquad
\mathbb E_\mu e^{\lambda m}\le(1-\lambda)^{-1}
\quad(0\le\lambda<1).
\]
Let \(S\) be the fair sign of the marked component and \(r(q)=\mathbb E(S\mid q)=d/m\). Color symmetry gives the exact information separation
\[
D(f\mu\Vert\mu)=D(m\mu\Vert\mu)+I(S;q),
\qquad I(S;q)\le\log2.
\]
The original fourth deficit becomes
\[
\delta=\mathbb E_\mu[m^2r^2]-\operatorname{Var}_\mu m.
\]
The mixture weighting in mutual information is \(m\mu\), whereas the first term of this deficit identity uses \(m^2\mu\). Neither the weights nor the common even fluctuation may be discarded.

The same current experiment gives
\[
\mathcal Q_w(v\in K)=\frac{\langle X\sigma_v\rangle^2}{C},
\]
and
\[
\mathcal Q_w(u\leftrightarrow v\text{ in the whole union})
=G_J(u,v)^2+
\frac{G_J(u,v)}C\operatorname{Cov}(X^2,\sigma_u\sigma_v).
\]
Thus the even allocation response is the enhanced connectivity of the entire sourced-plus-vacuum union over its two-vacuum counterpart. It is different from the marked component's occupation and from the scalar correction in a two-independent-component collision formula.

## Critical passage and scope

For a fixed finite source and a bounded allocation cylinder, the coloring expectation equals an expectation of a bounded local two-replica spin observable weighted by \((X^2+Y^2)/(2C)\). The forced-color version uses \(2P^2/C\). Therefore the outer free-box limit directly identifies the actual critical coloring outputs \(m\mu,f\mu,g\mu\), and the joint sign output.

This is an output-law theorem. It does not yet prove that complete-component coloring on an independently specified infinite-current realization is the same limit. The original finite-box connection-probability limits are identified by local spin moments, without interchanging a global event and weak convergence. The already reviewed critical source theorem supplies the separate full-allocation factorization needed in the deficit identity.

Only after this fixed-source passage may the source scale grow. The information ceilings remain uniform, but no positive scale-uniform response has been obtained. The entropy ceiling applies to the observed coloring; the full marked integer-current record is a different observation.

## Review and continuing task

The [nonparticipant review](../msg/current-color-source-review.md) reconstructs all equations (CC1)–(CC23), independently reads the fixed primary source, and checks diagonal marks, disconnected graphs, zero-current components, every source normalizer, the information weights, and the local-only critical limit. It finds no pending mathematical correction. Its earlier authorship of the inherited allocation-source theorem is explicitly separated from this new review.

The next work is a physical comparison controlling the even fluctuation, and a precisely normalized FK augmentation that may permit complete current-cluster convergence. Neither result is claimed in this batch. Source-only current geometry, extra-vacuum geometry and full-union connectivity must remain distinct.
