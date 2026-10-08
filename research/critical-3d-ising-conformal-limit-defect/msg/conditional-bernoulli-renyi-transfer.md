# Conditional Bernoulli score and Rényi transfer

Research date: 2026-10-08. This note isolates a scalar information theorem applicable to the proposed sequential physical-spin pinning route. It gives every finite-order Rényi divergence and an infinite-observation absolute-continuity conclusion from deterministic square-summable conditional log-odds derivatives. It does not infer relative entropy from Fisher information, and its scalar extrapolation does not alter an Ising coupling.

## Input

Let \(P_\theta\), \(0\le\theta\le1\), be consistent probability laws on a finite or countable sequence of spins \(Y_1,Y_2,\ldots\in\{-1,1\}\). Assume every finite pattern has positive probability. For each finite history \(\xi\in\{-1,1\}^{j-1}\), write

\[
p_{j,\theta}(\xi)=P_\theta(Y_j=1\mid Y_{<j}=\xi),
\qquad
\lambda_{j,\theta}(\xi)=\log\frac{p_{j,\theta}(\xi)}{1-p_{j,\theta}(\xi)}.
\tag{1}
\]

Assume these logits are continuously differentiable, allowing one-sided endpoint derivatives, and that deterministic constants \(\Lambda_j\ge0\) satisfy

\[
\sup_{\theta,\xi}|\partial_\theta\lambda_{j,\theta}(\xi)|\le\Lambda_j.
\tag{2}
\]

Define \(S_n=\sum_{j=1}^n\Lambda_j^2\). The physical pinning route may instead supply a bound \(\Gamma_j\) on both conditional log-probability derivatives. In that convention, (2) holds with \(\Lambda_j=2\Gamma_j\).

## Finite observation theorem

For every \(s,t\in[0,1]\), \(d=|t-s|\), and \(\alpha>1\),

\[
\boxed{\quad
D_\alpha(P_t^{(n)}\Vert P_s^{(n)})\le\frac\alpha8 d^2 S_n,
\qquad
D_\alpha(P_s^{(n)}\Vert P_t^{(n)})\le\frac\alpha8 d^2 S_n.
\quad}
\tag{3}
\]

Here \(P_\theta^{(n)}\) is the law of the first \(n\) spins, and \(D_\alpha(Q\Vert P)=(\alpha-1)^{-1}\log\mathbb E_P[(dQ/dP)^\alpha]\). In particular,

\[
D(P_t^{(n)}\Vert P_s^{(n)}),\ D(P_s^{(n)}\Vert P_t^{(n)})\le\frac18d^2S_n,
\qquad
J(P_s^{(n)},P_t^{(n)})\le\frac14d^2S_n.
\tag{4}
\]

In the conditional log-probability convention \(\Lambda_j=2\Gamma_j\), the bounds become \(D_\alpha\le(\alpha/2)d^2\sum_j\Gamma_j^2\) and \(J\le d^2\sum_j\Gamma_j^2\).

## Scalar proof

A Bernoulli law with logit \(\lambda\) has log normalizer \(\psi(\lambda)=\log(1+e^\lambda)\), and

\[
0\le\psi''(\lambda)=\frac{e^\lambda}{(1+e^\lambda)^2}\le\frac14
\quad\text{for every real }\lambda.
\tag{5}
\]

Let its two endpoint logits be \(x\) and \(x+\delta\). Its Rényi logarithmic moment is exactly

\[
(\alpha-1)D_\alpha
=\psi(x+\alpha\delta)-\alpha\psi(x+\delta)+(\alpha-1)\psi(x).
\tag{6}
\]

For \(g(v)=\psi(x+v\delta)\), the right side is

\[
(\alpha-1)\int_0^1 v g''(v)\,dv
+\int_1^\alpha(\alpha-v)g''(v)\,dv
\le\frac{\alpha(\alpha-1)}8\delta^2.
\tag{7}
\]

Both kernels are nonnegative. The same formula works for either sign of \(\delta\). Equation (2) gives \(|\delta|\le d\Lambda_j\) for every fixed history, proving the conditional scalar bound.

The values \(x+v\delta\) outside the interval between the two endpoint logits occur only in the explicit two-state identity (6). No extrapolated physical law \(P_\theta\), conditioned Ising susceptibility, or strengthened physical coupling is required.

## Conditional product proof

Under \(P_s\), the finite-pattern likelihood ratio is

\[
R_n=\frac{dP_t^{(n)}}{dP_s^{(n)}}
=\prod_{j=1}^n
\frac{P_t(Y_j\mid Y_{<j})}{P_s(Y_j\mid Y_{<j})}.
\tag{8}
\]

Conditioning the last factor on \(Y_{<n}\) and applying the scalar bound yields

\[
\mathbb E_{P_s}[R_n^\alpha\mid Y_{<n}]
\le R_{n-1}^\alpha
\exp\!\left[\frac{\alpha(\alpha-1)}8d^2\Lambda_n^2\right].
\tag{9}
\]

Iterating proves (3). Swapping the endpoints proves its other direction. The finite-alphabet limit \(\alpha\downarrow1\) gives (4); alternatively, use the ordinary entropy chain rule and the scalar \(\psi''\le1/4\) bound.

This argument retains each history under its actual endpoint law. There is no replacement of a transported conditional quantity by a matching-law expectation.

## Countably infinite observation

If \(S_\infty=\sum_j\Lambda_j^2<\infty\), then for every fixed endpoint pair the full countable-observation laws are mutually absolutely continuous, and (3)–(4) hold with \(n=\infty\).

Indeed, \(R_n\) is a nonnegative mean-one \(P_s\)-martingale. Equation (9) bounds its \(L^\alpha(P_s)\) norm uniformly for every fixed \(\alpha>1\). It converges in \(L^1\) to a mean-one limit \(R\), which identifies \(P_t=R P_s\) because both measures have the same finite restrictions. Applying the same argument with \(s,t\) reversed proves \(P_s\ll P_t\), and hence \(R>0\) almost surely. Fatou passes the moment bounds to \(R\); relative entropy is the supremum of the finite-observation relative entropies, giving (4).

The conclusion supplies likelihood and inverse-likelihood moments of every finite positive order. It does not assert bounded densities: square summability of the \(\Lambda_j\) is sufficient here, while an essential log-density range would normally use their absolute sum.

## Interface with the physical pin bound

The established homogeneous finite-pattern theorem makes the needed conditional probabilities differentiable: a conditional log probability is the difference of two positive finite-pattern log probabilities. A sharper spatial pinning argument can therefore be inserted directly into (2).

For example, let \(A\) be the previous observed vertices and \(a\notin A\) the next one. Write \(G_0\) for the positive physical zero-field reference propagator, \(S_A(x)=\sum_{b\in A}G_0(x,b)\), and \(m_A\) for its plus-pinned reference magnetization. Retaining the magnetization factor in the ghost calculation gives the following uncapped form of the spatial envelope:

\[
\mathcal C_{A,a}(j)=
G_0(x_j,a)S_A(y_j)+S_A(x_j)G_0(y_j,a)
+2S_A(x_j)S_A(y_j)\min\{1,S_A(a)\}.
\tag{10}
\]

The physical application requires the actual conditional-spin score estimate

\[
\left|\partial_\theta\log P_\theta(\sigma_a=\tau\mid\sigma_A=\xi)\right|
\le\frac{2\beta}{c_0}\sum_{j\in\mathbb Z}\mathcal C_{A,a}(j),
\tag{11}
\]

uniformly in the history and amplitude, and an explicit observation sequence for which the resulting \(\Gamma_j\) is square summable. The scalar theorem above is unconditional on any further Ising structure once (11) is supplied. The completed [sparse physical observation theorem](../work/sparse-observation-line-transfer.md) proves this score estimate with a sharper capped magnetization envelope and supplies an infinite quadratic observation ray. Its [independent review](sparse-observation-line-transfer-review.md) checks that physical argument separately from the scalar transfer lemma. The scalar theorem itself also received a complete [independent review](conditional-bernoulli-renyi-transfer-review.md).

## Scope

This is a new transfer lemma, not a solution of the dense-plane or complete-slab endpoint entropy problem. Its applicability depends on a deterministic square-summable conditional-score envelope for the chosen observation geometry. It concerns sparse observed spins under an actual homogeneous line change; it is distinct from sparse changes of the source itself.
