# A two-spin obstruction to a multivariate reciprocal-transform shortcut

Date: 2026-10-06. This is a finite ferromagnetic counterexample to a proposed auxiliary representation. It is not a counterexample to the specified critical three-dimensional scaling-limit proposition, to the proved fourth-cumulant matrix inequality, or to any higher matrix inequality that has not been proved here.

## 1. The proposed representation

For a finite zero-field ferromagnetic Ising vector \(\sigma\), put

\[
M(h)=\mathbb E e^{h\cdot\sigma},\qquad F(\theta)=M(i\theta)=\mathbb E e^{i\theta\cdot\sigma}.
\tag{V1}
\]

One possible way to search for higher signed quadratic-form inequalities is to ask whether \(1/F(\theta)\), near the origin, is always the moment generating function of a real random vector. A still stronger version would ask for an infinitely divisible representing law. Either version would supply matrix moment positivity not contained in a scalar Lee--Yang product.

The moment generating representation is already false for two ferromagnetically coupled spins.

## 2. Exact counterexample

Take two spins with zero-field law proportional to \(e^{J\sigma_1\sigma_2}\), and choose

\[
J=\frac12\log 7>0,\qquad g=\mathbb E\sigma_1\sigma_2=\tanh J=\frac34.
\tag{V2}
\]

Let \(X=\sigma_1-\sigma_2\). The two aligned configurations have total probability \((1+g)/2=7/8\); the two opposite configurations have total probability \((1-g)/2=1/8\), equally split. Hence

\[
\mathbb P(X=0)=\frac78,\qquad
\mathbb P(X=2)=\mathbb P(X=-2)=\frac1{16},
\]

\[
F(s,-s)=\mathbb E e^{isX}
=\frac78+\frac18\cos(2s)
=1-\frac{s^2}{4}+\frac{s^4}{12}+O(s^6).
\tag{V3}
\]

This function is nonzero in a neighborhood of zero. Direct series inversion gives

\[
\boxed{
\frac1{F(s,-s)}
=1+\frac{s^2}{4}-\frac{s^4}{48}+O(s^6).
}
\tag{V4}
\]

If \(1/F(\theta)\) were the moment generating function of a real vector \((W_1,W_2)\) on a neighborhood of the origin, its restriction to \(\theta=(s,-s)\) would be the moment generating function of \(W_1-W_2\). Exponential integrability on a two-sided neighborhood permits four differentiations under the expectation. Formula (V4) would then force

\[
\mathbb E(W_1-W_2)^4=4!\left(-\frac1{48}\right)=-\frac12,
\tag{V5}
\]

which is impossible for a real random variable. This disproves both proposed representations. All quantities in (V2)--(V5) are exact; no numerical positivity search or Fourier-transform formula is needed.

## 3. Scope of the obstruction

The signed direction in (V3) matters. The ordinary positive-source Lee--Yang theorem applies to \(f\cdot\sigma\) when \(f\ge0\). It does not provide a Lee--Yang theorem for \(\sigma_1-\sigma_2\). A scalar positive-source reciprocal product may therefore have a probability representation even though no compatible joint real-vector representation exists for all source directions.

For the actual Gaussian source, the unproved strengthening under investigation is different: whether, for a finite ferromagnet, \(f\ge0\), arbitrary signed \(r\), and \(m\ge1\),

\[
(-1)^m\kappa_{2m+2}\bigl(r\cdot\sigma,r\cdot\sigma,
\underbrace{f\cdot\sigma,\ldots,f\cdot\sigma}_{2m}\bigr)\ge0,
\tag{V6}
\]

or whether \(u\mapsto\operatorname{Cov}_{\sqrt u f}(\sigma)\) is completely monotone in matrix order. In the latter statement, complete monotonicity would mean

\[
(-1)^m\frac{d^m}{du^m}\operatorname{Cov}_{\sqrt u f}(\sigma)\succeq0
\quad(u>0,\ m\ge0).
\tag{V7}
\]

Equation (V7), if established with a continuous analytic extension at \(u=0\), would imply (V6), since

\[
\left.\frac{d^m}{du^m}\operatorname{Cov}_{\sqrt u f}(\sigma_i,\sigma_j)\right|_{u=0}
=\frac{m!}{(2m)!}\kappa_{2m+2}(\sigma_i,\sigma_j,f\cdot\sigma,\ldots,f\cdot\sigma).
\tag{V8}
\]

The converse has not been claimed: signs of all Taylor coefficients at zero do not by themselves establish complete monotonicity on an entire positive half-line.

The case \(m=1\) of (V6) is proved in the preceding batch by differentiating Ding--Song--Sun's arbitrary-field covariance maximum at zero. That maximum controls the second derivative. It does not fix every higher even derivative. The two-spin counterexample (V2) rules out the joint reciprocal representation as a general proof route for (V6)--(V7); it does not disprove either displayed inequality.

## 4. Primary-source checkpoint

The already retained scalar product is in Charles M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee--Yang Theorem*, Communications in Mathematical Physics **41** (1975), 1--9, [readable primary PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). The mathematical text through Theorem 11 was read in this branch. Theorems 1--7 concern the canonical positive-source scalar class and its moment/cumulant consequences; Theorems 8--10 distinguish that source cone from general signed tests and give subsequential compactness. None supplies the multivariate representation disproved above.

The publisher record for S. B. Shlosman, *Signs of the Ising model Ursell functions*, Communications in Mathematical Physics **102** (1986), 679--686, [DOI 10.1007/BF01221652](https://doi.org/10.1007/BF01221652), was inspected. Attempts to retrieve its full primary PDF through Project Euclid and Springer did not return readable proof text in this branch. Its abstract identifies alternating point-Ursell signs and a random-current/combinatorial proof; this is a locator only and does not certify a higher signed matrix inequality.

Federico Camia, Jianping Jiang, and Charles M. Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), 7 March 2023, was inspected for Theorem 1, Theorem 2 and its full short proof, and the random-current derivation in Section 2. The lengthy Section 3 combinatorial proof was not fully audited here. Theorem 1 states a sign for the derivative with respect to an individual nonnegative pair coupling, with fixed spin marks. It is not stated as (V6) or (V7), and no such strengthening is adopted.

Shengchun Yu, *A note on Ursell functions for the Blume--Capel model*, [arXiv:2609.04610v1](https://arxiv.org/html/2609.04610v1), 4 September 2026, was read as a locator for the older Ising reference. Its proof of the Blume--Capel sign theorem imports Shlosman's Ising result. It is not a substitute proof of that Ising theorem or of (V6)--(V7), and no result from the Blume--Capel model is used in this unit's critical Ising claim.

Finite exploratory calculations were used only to decide which strengthening warranted analytic attention. Absence of a numerical counterexample is not retained as a theorem, and no higher signed sign or complete-monotonicity claim is adopted. The exact obstruction (V2)--(V5) and the source-scope distinctions above are the completed results of this checkpoint.
