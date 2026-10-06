# Positive-probe tails force a quantitative Lee–Yang mass remainder

Research continuation, 2026-10-06. The native input is the newly proved packing theorem for every fixed nonzero nonnegative Schwartz probe of the critical nearest-neighbor Ising field. The root agent proposed the quantitative remainder estimate below; the pure-power agent independently checked the proof and added an explicit sharpness example and a limit comparison.

The estimate constrains every standardized scalar tangent of the actual lattice family. It does not prove a low-root limit, a non-Gaussian anchor, or convergence of the original normalization.

## 1. Inputs and the exact canonical coordinates

Fix one nonzero \(f\ge0\) in Schwartz space, and let \(Y\) be any subsequential law of

\[
Y_{f,N}=\frac{\sum_xf(x/N)\sigma_x}
{\sqrt{\operatorname{Var}(\sum_xf(x/N)\sigma_x)}}.
\]

The uniform moment envelope preserves \(\mathbb EY=0\) and \(\mathbb EY^2=1\). The positive-probe packing theorem proves, with constants independent of the particular tangent,

\[
\mathbb P(Y\ge x),\ \mathbb P(Y\le-x)
\ge e^{-C_f(1+x^6)}\qquad(x\ge0).
\tag{1.1}
\]

Its Legendre optimization gives

\[
\Lambda(t):=\log\mathbb E e^{tY}
\ge c_0|t|^{6/5}-C_0,\qquad
\Lambda(t)\le t^2/2.
\tag{1.2}
\]

The already proved Lee–Yang representation, in the unit's Lee–Yang coordinate note, has the normalization

\[
M(z):=\mathbb E e^{zY}
=e^{gz^2/2}\prod_{j\ge1}\left(1+\frac{p_jz^2}{2}\right),
\qquad
p_1\ge p_2\ge\cdots\ge0,
\qquad g+\sum_jp_j=1.
\tag{1.3}
\]

Here \(p_j=2/r_j^2\), where \(r_j\) is a positive imaginary zero distance of the standardized moment generating function, with multiplicities. A finite zero list is completed with zero masses.

For clarity about the hypotheses: the positive-source Lee–Yang theorem and the even canonical product were independently rechecked against [Newman, CMP 41 (1975), Theorem 1 and Proposition 2](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). For a fixed lattice scale, nonnegative Schwartz coefficients are absolutely summable, so finite-source truncation converges in the uniform random-variable norm and locally uniformly in the entire source parameter. Hurwitz preserves the Lee–Yang zero property. The uniform Gaussian exponential bound then gives the same property for each scalar tangent and the representation (1.3).

The parameter \(g\ge0\) is the coefficient of a Gaussian entire factor. The residual product is not asserted to be a moment generating function by itself, so no independent Gaussian decomposition is being assumed.

## 2. Quantitative mass beyond the first \(J\) zeros

For every integer \(J\ge1\), define

\[
R_J:=g+\sum_{j>J}p_j.
\tag{2.1}
\]

**Theorem.** There is a constant \(c_f>0\), independent of the chosen scalar tangent and of \(J\), such that

\[
\boxed{R_J\ge c_fJ^{-2/3}\qquad(J\ge1).}
\tag{2.2}
\]

**Proof.** Since \(M\) is the moment generating function of an actual probability law, \(\Lambda\) is convex on the real line and \(\Lambda(0)=0\). Therefore, for \(t>0\),

\[
\Lambda'(t)\ge\frac{\Lambda(t)}t.
\tag{2.3}
\]

Choose \(t_0\ge1\), depending only on the constants in (1.2), so that

\[
\frac{\Lambda'(t)}t\ge c_1t^{-4/5}\qquad(t\ge t_0)
\tag{2.4}
\]

for one fixed \(c_1>0\); for example, absorb \(C_0/t^2\) into one-half of \(c_0t^{-4/5}\).

Taking a real logarithm of (1.3) is legitimate because every factor is positive for real \(t\). Its logarithmic series and derivative series converge uniformly on compact real intervals: the former is bounded by \(t^2\sum_jp_j/2\), and the absolute derivative of the \(j\)-th term is at most \(|t|p_j\). Thus

\[
\frac{\Lambda'(t)}t
=g+\sum_{j\ge1}\frac{p_j}{1+p_jt^2/2}.
\tag{2.5}
\]

Convexity is used for the complete cumulant generating function of the actual law. Individual logarithms in (1.3) need not be convex, and arbitrary admissible-looking mass lists need not define probability laws.

For the first \(J\) terms,
\(p_j/(1+p_jt^2/2)\le2/t^2\). For the remaining terms, the same fraction is at most \(p_j\). Combining (2.4) and (2.5) gives

\[
R_J\ge c_1t^{-4/5}-\frac{2J}{t^2}
\qquad(t\ge t_0).
\tag{2.6}
\]

Choose a fixed \(A\ge t_0\) such that \(A^{6/5}\ge4/c_1\), and put \(t=AJ^{5/6}\). Both terms in (2.6) then have order \(J^{-2/3}\), with

\[
R_J\ge
\left(c_1A^{-4/5}-2A^{-2}\right)J^{-2/3}
\ge\frac{c_1}{2}A^{-4/5}J^{-2/3}.
\]

This proves (2.2) for all \(J\ge1\), including the finitely small indices, with one constant uniform over the scalar tangents. \(\square\)

In particular, when \(g=0\), the unsummed variance mass in high-index zeros cannot decay faster than this power. The estimate does not say that each individual mass has a pointwise lower bound.

## 3. Endpoint divergence when the Gaussian coefficient vanishes

If \(g=0\), then

\[
\boxed{\sum_jp_j^{3/5}=\infty,\qquad
\sum_jr_j^{-6/5}=\infty.}
\tag{3.1}
\]

One direct proof retains the endpoint exponent exactly. There is a finite numerical constant \(C\) such that
\(\log(1+u)\le Cu^{3/5}\) for \(u\ge0\). If the first sum in (3.1) were finite, then

\[
\frac{\log(1+p_jt^2/2)}{t^{6/5}}
\le Cp_j^{3/5}.
\]

Each fixed summand tends to zero as \(t\to\infty\). Dominated convergence and \(g=0\) would imply \(\Lambda(t)/t^{6/5}\to0\), contradicting (1.2). The zero-distance formulation follows from \(p_j=2/r_j^2\).

The stronger remainder estimate also excludes \(p_j=o(j^{-5/3})\) when \(g=0\): that pointwise upper estimate would give
\(\sum_{j>J}p_j=o(J^{-2/3})\). Neither assertion is claimed when \(g>0\); the Gaussian term can supply the entire lower growth.

## 4. The power \(2/3\) is sharp for the stated probabilistic inputs

This section is an explicit comparison class, not a proposed tangent of the critical cubic Ising model.

Let \((\epsilon_j)_{j\ge1}\) be independent symmetric signs, put

\[
a_j=cj^{-5/6},\qquad
c=\left(\sum_{j\ge1}j^{-5/3}\right)^{-1/2},
\qquad
X=\sum_{j\ge1}a_j\epsilon_j.
\tag{4.1}
\]

The partial sums are an \(L^2\)-bounded martingale, so the series converges in \(L^2\) and almost surely. It is symmetric and has variance one. The products

\[
M_X(z)=\prod_{j\ge1}\cosh(a_jz)
\tag{4.2}
\]

converge locally uniformly because \(\sum_ja_j^2=1\). They are the moment generating function of \(X\): the finite products have uniform exponential bounds, which justify passage from the partial-sum laws. In particular,
\(M_X(t)\le e^{t^2/2}\).

The first \(m\) signs are all positive with probability \(2^{-m}\). The remaining series is independent and symmetric, hence is nonnegative with probability at least one-half. Since
\(\sum_{j\le m}a_j\ge cm^{1/6}\),

\[
\mathbb P(X\ge cm^{1/6})\ge2^{-(m+1)}.
\tag{4.3}
\]

Thus \(X\) has the same lower-tail power six. For completeness its upper-tail power also matches: use
\(\log\cosh u\le\min\{|u|,u^2/2\}\), split the sum at
\(J=\lceil|t|^{6/5}\rceil\), and use
\(\sum_{j\le J}j^{-5/6}\le CJ^{1/6}\) and
\(\sum_{j>J}j^{-5/3}\le CJ^{-2/3}\). This gives
\(\log M_X(t)\le C|t|^{6/5}\) for \(|t|\ge1\).
Chernoff optimization then gives a matching upper bound
\(\mathbb P(|X|\ge x)\le2e^{-cx^6}\) for sufficiently large \(x\).

The paired zero product of each hyperbolic cosine gives the mass list

\[
p_{j,k}=
\frac{2a_j^2}{\pi^2(k-\tfrac12)^2},
\qquad j,k\ge1.
\tag{4.4}
\]

The masses sum to \(\sum_ja_j^2=1\), so \(g=0\). Let
\(\mathcal N(u)=\#\{(j,k):p_{j,k}\ge u\}\). Direct counting gives

\[
\mathcal N(u)=
\sum_{k\ge1}
\left\lfloor
\left(\frac{2c^2}{\pi^2u}\right)^{3/5}
(k-\tfrac12)^{-6/5}
\right\rfloor.
\]

After multiplication by \(u^{3/5}\), each summand converges and is dominated by a constant times the summable sequence
\((k-\tfrac12)^{-6/5}\). Hence

\[
\mathcal N(u)\sim D u^{-3/5},\qquad
D=\left(\frac{2c^2}{\pi^2}\right)^{3/5}
\sum_{k\ge1}(k-\tfrac12)^{-6/5}>0.
\tag{4.5}
\]

Inverting this monotone counting relation, with multiplicities retained, shows that the decreasing rearrangement satisfies

\[
p_J\sim D^{5/3}J^{-5/3},\qquad
\boxed{\sum_{j>J}p_j\sim\frac32D^{5/3}J^{-2/3}.}
\tag{4.6}
\]

Therefore the lower power in (2.2) cannot be strengthened using only the tail and Lee–Yang inputs used in its proof.

## 5. Uniform tail control and \(g=0\) do not prevent low roots from escaping

Take independent copies \(X_1,\ldots,X_L\) of (4.1) and define

\[
Z_L=L^{-1/2}\sum_{\ell=1}^LX_\ell.
\tag{5.1}
\]

Its canonical masses are the masses of \(X\), divided by \(L\) and each repeated \(L\) times. Thus \(g_L=0\) for every \(L\), but its largest mass is \(p_1/L\to0\). Its first positive zero distance grows as \(\sqrt L\).

The tail lower bounds can be chosen uniformly in \(L\). Here is a direct proof retaining the block-count quantifier.

If \(m\le L\), partition the \(L\) copies into \(m\) groups, each with at least \(L/(2m)\) copies. Their contributions to \(Z_L\) are independent, each with variance at least \(1/(2m)\) and fourth moment at most three times the variance squared. The same Paley–Zygmund and symmetry argument gives probability at least \(24^{-m}\) that their sum is at least \(\tfrac12\sqrt m\), hence at least \(\tfrac12m^{1/6}\).

If \(m>L\), select \(m\) distinct sign variables from the first
\(k=\lceil m/L\rceil\) levels of the \(L\) series. Every selected coefficient is at least

\[
\frac{ck^{-5/6}}{\sqrt L}
\ge c\,2^{-5/6}L^{1/3}m^{-5/6}
\ge c\,2^{-5/6}m^{-5/6}.
\]

Make those \(m\) signs positive and require the independent symmetric remainder to be nonnegative. The probability is at least \(2^{-(m+1)}\), and the resulting sum is at least a fixed multiple of \(m^{1/6}\).

Together the two cases give

\[
\mathbb P(Z_L\ge c_*m^{1/6}),
\ \mathbb P(Z_L\le-c_*m^{1/6})
\ge\tfrac12\,24^{-m}
\quad(m,L\ge1),
\tag{5.2}
\]

with one \(c_*>0\). Thus all the tail and moment-generating lower constants, and consequently the constant in (2.2), may be chosen uniformly throughout this family.

Nevertheless
\[
\log\mathbb E e^{tZ_L}
=L\log M_X(t/\sqrt L)\longrightarrow t^2/2
\]
locally uniformly, by the analytic variance-one expansion at zero. Also
\[
3-\mathbb EZ_L^4
=\frac{2}{L}\sum_ja_j^4\longrightarrow0.
\]
The laws converge to a Gaussian while all their prelimit Gaussian coefficients vanish.

Alternating the law of \(X\) with \(Z_L\) as \(L\to\infty\) gives two distinct subsequential scalar laws while preserving these uniform abstract tail and Lee–Yang constraints. This comparison does not assert that such alternation occurs along critical Ising lattice scales. It establishes that the newly proved scalar constraints alone do not give the missing non-Gaussian anchor or low-root convergence.

## 6. Consequence for the research priorities

For every actual positive-probe scalar tangent, (2.2) gives an unconditional lower bound on the variance mass omitted after finitely many leading zeros, including the Gaussian coefficient. When the Gaussian coefficient vanishes, the zero masses have the quantitative tail lower bound and the endpoint divergence (3.1).

The bound concerns mass at a single limiting law. It has no scale derivative and controls neither the signs nor the accumulated variation of the low-root velocities. In the finite-zero approximation used elsewhere in the unit, \(R_J\) is retained as the compensating Gaussian coefficient; the error is controlled by squared tail masses. The lower bound on \(R_J\) therefore does not invalidate that approximation or supply a convergence estimate for its remaining coordinates.

All these statements are invariant under a positive rescaling of the raw scalar source followed by own-variance normalization. To determine \(b_{\lambda N}/b_N\) or a pure-power amplitude, one still needs information linking raw covariances or their response across different lattice scales.
