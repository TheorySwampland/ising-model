# Independent review: positive-probe tails and Lee--Yang mass remainder

Reviewer: `full_sequence`. Date: 2026-10-06.
Reviewed frozen file: `positive-tail-lee-yang-mass-bound.md`.
SHA-256:
`aa86bd1094cd4d7aa385ec24fb84052e1b9eb7ea95bd167cbba7ee3bc04f6fa5`.

**Verdict:** the complete proof passes. No correction is requested.
The quantitative remainder, its endpoint consequence, the sharpness
constant, and the uniform comparison family in Section 5 all have the
stated scope.

## 1. Canonical representation and its quantifiers

I reopened the primary source:
[Newman, *Inequalities for Ising Models and Field Theories which Obey
the Lee--Yang Theorem*, CMP 41 (1975)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf).
Theorem 1 permits nonnegative linear coefficients in finite
ferromagnetic systems with the stated even single-spin measures.
Rademacher spins satisfy those hypotheses. Proposition 2 applies to an
actual random variable whose MGF is even, entire with a quadratic
exponential envelope, and has only imaginary zeros. It supplies a
nonnegative quadratic entire coefficient and a square-summable
inverse-zero list, including empty or finite lists.

For this application, free boxes first give the finite-source property
in the prescribed infinite state, since each fixed source is a bounded
local random variable. Nonnegative Schwartz coefficients are absolutely
summable at each fixed lattice scale, so finite-source truncation
converges uniformly as a random variable and locally uniformly in the
entire parameter. Along a normalized scalar subsequence, the common
Gaussian exponential envelope gives uniform exponential integrability
and locally uniform entire convergence. The limit at zero is one, so
Hurwitz preserves zero-freeness off the imaginary axis at each passage.
The tangent therefore meets Proposition 2's hypotheses.

Differentiating at zero gives
\(g+\sum_jp_j=1\), with \(p_j=2/r_j^2\). The source is fixed
throughout; the packing constants are uniform over its scalar tangent
laws, not over all possible test functions. Neither the canonical
product nor its factors are asserted to define an independent
probabilistic decomposition.

## 2. Quantitative remainder and endpoint divergence

Only the complete real cumulant generating function is used as a
convex function. Since \(\Lambda(0)=0\),
\(\Lambda'(t)\ge\Lambda(t)/t\). The packing lower bound gives,
after choosing one uniform \(t_0\),
\(\Lambda'(t)/t\ge c_1t^{-4/5}\) for \(t\ge t_0\).

The real logarithmic product and its derivative converge uniformly on
compact intervals because \(\sum p_j\le1\). Thus

\[
\frac{\Lambda'(t)}t
=g+\sum_j\frac{p_j}{1+p_jt^2/2}
\le R_J+2J/t^2.
\]

For \(t=AJ^{5/6}\), both comparison terms scale as \(J^{-2/3}\).
The condition \(A\ge t_0\) covers every \(J\ge1\), and
\(A^{6/5}\ge4/c_1\) leaves at least half the positive term.
Consequently \(R_J\ge c_fJ^{-2/3}\) holds with one constant
independent of the tangent and the index. There is no assumption that
an individual factor's logarithm is convex.

If \(g=0\) and \(\sum p_j^{3/5}<\infty\), the elementary
bound \(\log(1+u)\le Cu^{3/5}\) permits dominated convergence
after division by \(t^{6/5}\). Each individual divided term tends
to zero, contradicting the packing growth. This proves the endpoint
divergence exactly, including the power \(6/5\) for inverse zero
distances. Likewise \(p_j=o(j^{-5/3})\) would make the tail
\(o(J^{-2/3})\). These two statements correctly require \(g=0\).

## 3. Rademacher example and sharpness constants

The series \(X=\sum_jc j^{-5/6}\epsilon_j\) is a bounded-in-
\(L^2\) martingale limit and has variance one. Its MGF is the
locally uniformly convergent product of the actual Rademacher MGFs.
The Gaussian exponential envelope justifies that product as an MGF,
not merely as a formal entire function.

All first \(m\) signs positive and an independent symmetric
remainder nonnegative give probability at least \(2^{-(m+1)}\)
above a threshold of order \(m^{1/6}\). Splitting
\(\sum\log\cosh(a_jt)\) at \(j\asymp|t|^{6/5}\) gives the
matching MGF upper growth and Chernoff upper-tail power six.

The positive imaginary zeros of \(\cosh(a_jz)\) are at distances
\(\pi(k-1/2)/a_j\). Hence the masses are exactly
\(2a_j^2/[\pi^2(k-1/2)^2]\), whose total is one. Counting and
dominated convergence give

\[
\mathcal N(u)\sim D u^{-3/5},\qquad
D=(2c^2/\pi^2)^{3/5}\sum_{k\ge1}(k-1/2)^{-6/5}.
\]

Monotone inversion with multiplicities yields
\(p_J\sim D^{5/3}J^{-5/3}\). Summing that regularly decreasing
power gives the constant \(3/2\) in
\(\sum_{j>J}p_j\sim(3/2)D^{5/3}J^{-2/3}\). Thus the claimed
power is sharp within the probabilistic input class used by the
argument. The example is explicitly not identified as an Ising tangent.

## 4. Uniform tails while all low roots escape

For \(Z_L=L^{-1/2}\sum_{\ell=1}^LX_\ell\), every mass of
\(X\) is divided by \(L\) and repeated \(L\) times. Its total
remains one, so \(g_L=0\) for every finite \(L\), while each
fixed leading mass tends to zero.

The two-case uniform-tail proof checks as follows.

* If \(m\le L\), groups of the copies can be chosen with size
  at least \(L/(2m)\). Each group contribution has variance at
  least \(1/(2m)\), fourth moment at most three times its variance
  squared, and symmetric law. Its positive threshold event has
  probability at least \(1/24\). Independence between the groups
  gives probability at least \(24^{-m}\) for a sum above
  \(\sqrt m/2\ge m^{1/6}/2\).
* If \(m>L\), the first \(k=\lceil m/L\rceil\) levels
  contain at least \(m\) distinct signs. Each selected coefficient
  is at least \(c2^{-5/6}L^{1/3}m^{-5/6}\), and hence at least
  \(c2^{-5/6}m^{-5/6}\). Requiring those signs positive and the
  independent remaining series nonnegative gives probability at least
  \(2^{-(m+1)}\) above a uniform multiple of \(m^{1/6}\).

Thus the same lower-tail, MGF-growth, and \(R_J\) constants apply
for every \(m,L\). Nevertheless the analytic variance-one expansion
gives \(L\log M_X(t/\sqrt L)\to t^2/2\) on each fixed
compact set, and the Binder deficit is
\(2L^{-1}\sum a_j^4\to0\). The Gaussian limit has \(g=1\).
There is no contradiction: \(g\) need not be continuous when zeros
escape and their variance mass is retained in the limiting quadratic
factor. The product formula tracks this transition exactly.

Alternation with the fixed non-Gaussian law \(X\) therefore proves
that these uniform scalar constraints alone allow distinct subsequential
laws. It does not assert a scale trajectory, an Ising realization of
that alternation, or a counterexample to the original conjecture.

## Scope

The actual-model result is a lower bound on canonical variance mass
remaining after a finite zero prefix, uniform over scalar tangents of
one fixed positive probe. It gives no lower bound on the first zero
mass, no centered root-response summability, no full-sequence law, and
no raw normalization amplitude. The companion finite-zero entire
approximation keeps this remainder as a quadratic factor and controls
its error by squared masses, so the new lower bound does not invalidate
that approximation. All these limits and distinctions are correctly
preserved in the frozen appendix.
