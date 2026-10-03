# A two-fiber Bochner identity and a full even-gap transfer

Research date: 2026-10-03. Baseline: `4842e006ae294eaa337b916ae674423626bdabe5`. This note retains the complete binary-output probability law and its arithmetic-conductance generator. It supplies a sufficient conditional-covariance criterion for the full even gap, with a self-contained finite-dimensional proof. The companion [application](tree-binary-even-gap.md) verifies the criterion on every finite ferromagnetic forest, using a primary correlation inequality. The criterion is not established for the critical cubic overlap field.

## 1. Operators and a general criterion

Let p be a strictly positive law on {-1,+1}^n. For u^i obtained by flipping coordinate i, define the signed derivative

\[
 \partial_i f(u)=\frac{u_i}{2}[f(u)-f(u^i)].
 \tag{1}
\]

It is independent of u_i. Use the complete output Dirichlet form and nonnegative self-adjoint operator

\[
 \mathcal E_p(f)=\sum_i\mathbb E_p(\partial_i f)^2,
 \qquad
 A=\sum_i A_i,\quad
 A_i f(u)=\frac{p(u)+p(u^i)}{4p(u)}[f(u)-f(u^i)].
 \tag{2}
\]

Thus E_p(f)=<f,Af>_p. The connected hypercube and positive weights imply that ker A consists exactly of constants. A is not the uniform flip operator or the latent Ising generator.

Suppose there is a number 0<=a<1 such that, for all distinct i,j and all outside configurations z,

\[
 |\mathbb E(U_i\mid U_{-(i,j)}=z)|\le a,\qquad
 \min_{u,v}\mathbb P(U_i=u,U_j=v\mid U_{-(i,j)}=z)
 \ge\frac{(1-a)^2}{4}.
 \tag{3}
\]

For n=1 this condition is vacuous. Let K be a symmetric entrywise nonnegative matrix with zero diagonal which bounds the absolute two-site conditional covariances:

\[
 |\operatorname{Cov}(U_i,U_j\mid U_{-(i,j)}=z)|\le K_{ij}.
\]

Put

\[
 \varepsilon=\frac{\|K\|_{2\to2}}{(1-a)^3}.
 \tag{4}
\]

**Theorem 1.** If epsilon<1, then every real f satisfies

\[
 \mathcal E_p(f)\ge(1-\varepsilon)\operatorname{Var}_p f.
 \tag{5}
\]

If p(-u)=p(u), then every even real f satisfies the stronger inequality

\[
 \boxed{\mathcal E_p(f)\ge2(1-\varepsilon)\operatorname{Var}_p f.}
 \tag{6}
\]

There is no polynomial-degree restriction or factor depending on n. The matrix norm in (4) is the norm of one entrywise envelope; it is NOT a supremum of the norms of conditional covariance matrices. These quantities cannot be interchanged.

## 2. Exact two-coordinate calculation

Fix i!=j and an outside configuration. Write the conditional two-bit law as

\[
 \pi(u,v)=\tfrac14(1+mu+nv+ruv),\qquad
 k=r-mn,
\]

and the restriction of f as

\[
 f(u,v)=a_0+b u+c v+d uv.
\]

All four probabilities are positive. On this fiber,

\[
 \partial_i f=b+dv,\quad \partial_j f=c+du,\quad
 \partial_i\partial_j f=d.
\]

The conditional marginals are pi_1(u)=(1+mu)/2 and pi_2(v)=(1+nv)/2. From (2),

\[
 A_i f=\frac{u\pi_2(v)}{2\pi(u,v)}(b+dv),\qquad
 A_j f=\frac{v\pi_1(u)}{2\pi(u,v)}(c+du).
\]

**Two-fiber identity.**

\[
 \boxed{\mathbb E_\pi[A_i f A_j f]
 =d^2-\frac{k}{16}\sum_{u,v=\pm1}
       \frac{(b+dv)(c+du)}{\pi(u,v)}.}
 \tag{7}
\]

To verify it, note that pi_1(u)pi_2(v)=pi(u,v)-k uv/4. In the expectation of the product of the preceding two formulas, the pi term contributes (1/4)sum uv(b+dv)(c+du)=d^2. The remaining term is exactly the second term of (7). No sign for that correction is assumed, even if k>=0.

Equation (3), Cauchy-Schwarz on the four signs, and the conditional marginal bounds give

\[
 \left|\frac{k}{16}\sum_{u,v}
 \frac{(b+dv)(c+du)}{\pi(u,v)}\right|
 \le\frac{|k|}{(1-a)^2}\sqrt{b^2+d^2}\sqrt{c^2+d^2}
\]

\[
 \le\frac{|k|}{(1-a)^3}
 \sqrt{\mathbb E_\pi(\partial_i f)^2\,
       \mathbb E_\pi(\partial_j f)^2}.
 \tag{8}
\]

The last step uses E_pi(b+dv)^2>= (1-|n|)(b^2+d^2), and the analogous estimate with m. For independent conditional coordinates k=0, identity (7) is exactly d^2, even with nonzero one-bit biases.

For a single coordinate, writing m_i=E[U_i|U_-i] gives the separate exact identity

\[
 \mathbb E_p(A_i f)^2
 =\mathbb E_p\frac{(\partial_i f)^2}{1-m_i^2}
 \ge\mathbb E_p(\partial_i f)^2.
 \tag{9}
\]

This does not require (3).

## 3. Bochner bound and parity doubling

Expand ||Af||_2^2 into diagonal and ordered off-diagonal terms. Apply (7)--(9), then Cauchy-Schwarz over the outside configurations. With z_i=(E_p(partial_i f)^2)^(1/2), the sum of the error bounds is at most

\[
 (1-a)^{-3}\sum_{i\ne j}K_{ij}z_i z_j
 \le\varepsilon\sum_i z_i^2=\varepsilon\mathcal E_p(f).
\]

Therefore the following estimate holds for every f:

\[
 \boxed{\|Af\|_2^2\ge
 (1-\varepsilon)\mathcal E_p(f)
 +\sum_{i\ne j}\mathbb E_p(\partial_i\partial_j f)^2.}
 \tag{10}
\]

The second sum is over ordered pairs. On an unbiased product cube, (10) is equality with epsilon=0. Apply (10) to a nonconstant eigenfunction of the finite self-adjoint A and discard its last term: lambda^2>= (1-epsilon)lambda. This proves the full Poincare inequality (5).

Now assume p and f are even. Each partial_i f is odd under global inversion, hence has mean zero under the SAME complete law p. Apply the already established full inequality (5) to partial_i f. Since partial_i partial_i f=0,

\[
 \sum_{j\ne i}\mathbb E_p(\partial_j\partial_i f)^2
 \ge(1-\varepsilon)\mathbb E_p(\partial_i f)^2.
 \tag{11}
\]

Sum (11) in i and insert it into (10). This gives ||Af||^2>=2(1-epsilon)E_p(f) for every even f. The operator A preserves parity, because p is even. Applying this bound to its nonconstant even eigenfunctions proves (6).

This is why the factor two is justified: signed differentiation takes even functions into mean-zero odd functions. The argument does not incorrectly assume that an even function has no first component in a biased product basis. Nor does it extend a lower bound from quadratic polynomials to all functions. All spaces here are complete finite function spaces.

## 4. Binary-output specialization

Let X be any sign vector and U_i=X_i eta_i, with independent channel signs of nonnegative means theta_i<1. Write q_i=theta_i^2 and a=max theta_i. Conditional on the outputs away from i,j, the two remaining channels still have independent noise conditional on X. Consequently (3) holds directly: both factors 1+theta_i u X_i are at least 1-a, and the conditional one-bit mean has magnitude at most a.

The latent conditional law is precisely a linear tilt by

\[
 h_k=\begin{cases}
 \operatorname{atanh}(\theta_k)u_k,&k\in D\setminus\{i,j\},\\
 0,&k=i,j.
 \end{cases}
 \tag{12}
\]

Coordinates outside the observed set also have zero field. Thus

\[
 \operatorname{Cov}(U_i,U_j\mid U_{-(i,j)})
 =\theta_i\theta_j\operatorname{Cov}_{h^{ij,u}}(X_i,X_j).
 \tag{13}
\]

A symmetric nonnegative envelope L_ij for the absolute latent covariances at JUST the punctured binary fields (12) supplies K_ij=theta_i theta_j L_ij for i!=j and K_ii=0. If

\[
 \frac{\|K\|}{(1-\sqrt{q_*})^3}<\frac12,
\]

the complete even binary gap is greater than one. The statement only needs these punctured fields, not arbitrary magnitudes at every site. However taking an entrywise envelope before its norm is a potentially expensive worst-case operation; the proof has not bounded that envelope for critical cubic overlaps.

Equation (7) also records the exact correction before a supremum or an absolute value is taken. It remains available for an averaged, source-sensitive alternative. No bound on that averaged correction sufficient for the critical problem is claimed here.

## 5. Verification

The standalone [checker](../checks/check_discrete_bochner.py) tests the two-fiber identity, the summed Bochner estimate, and full/even generalized eigenvalue lower bounds through exact covariance/Dirichlet matrix PSD elimination. Inputs include non-Ising priors with and without inversion symmetry. Forest applications compare original two replicas with the squared-edge overlap law, retain proper observed marginals, and check all conditional pair configurations. The [report](../output/discrete-bochner-checks.json) records its script hash and counts.

All calculations use rational arithmetic in the available environment. The universal proof is Sections 1--4; finite checks are regression evidence, not substitutes for it. This is a labeled self-review with a separate direct-operator implementation, not independent-agent or proof-assistant certification. No claim of literature-wide novelty is made. Only the continuation unit is modified.
