# Geometric scale drift

Written 2026-09-29. This note seeks a convergence mechanism for the exact critical free Ising state. It derives a differentiable observable for the scale drift, an equivalent criterion for regular variation, and a sufficient integrability criterion for convergence of the law. It also gives exact finite Ising counterchecks to several proposed monotonicity shortcuts. No required large-scale drift estimate is proved here.

Mathematical notation and the model follow [the problem](../input/problem.md).

## Differentiating geometric scale

Use the nonnegative radial compact smooth plateau test \(\psi\) and variance normalization from [the normalization flow](normalization-flow.md). Write

\[
t=\log(1/a),\qquad
Y_t(f)=X_{e^{-t}}(f),\qquad
Q_t(f,g)=\mathbb E[Y_t(f)Y_t(g)],\qquad
A f(x)=-x\cdot\nabla f(x).
\]

Let

\[
N(t)=\mathbb E\left[\sum_x\sigma_x\psi(e^{-t}x)\right]^2,
\qquad k(t)=\frac12\frac{d}{dt}\log N(t).
\tag{1}
\]

The Ising measure is held fixed at \(\beta_c,h=0\). Only the test and its variance normalization change. Differentiating the lattice sum is justified locally uniformly in \(t\) by rapid decay; for the compact normalization test the sum is locally finite. Since \(Q_t(\psi,\psi)=1\), exact identities are

\[
\begin{aligned}
k(t)&=Q_t(\psi,A\psi),\\
\frac{d}{dt}Y_t(f)&=Y_t(Af)-k(t)Y_t(f),\\
\frac{d}{dt}Q_t(f,g)
&=Q_t(Af,g)+Q_t(f,Ag)-2k(t)Q_t(f,g),\\
k'(t)&=Q_t(A\psi,A\psi)+Q_t(\psi,A^2\psi)-2k(t)^2.
\end{aligned}
\tag{2}
\]

Because \(\psi\ge0\), \(A\psi\ge0\), and every lattice covariance is nonnegative, \(k(t)\ge0\). The second line of (2) contains a subtractive normalization term; this term is essential.

The one-test compactness bound controls \(Q_t(f,g)\) by a fixed Schwartz seminorm for all sufficiently large \(t\). Applying it to \(\psi,A\psi,A^2\psi\) gives

\[
0\le k(t)\le C_\psi,\qquad |k'(t)|\le C_\psi'.
\tag{3}
\]

Repeated differentiation similarly gives bounded higher derivatives. The coefficient \(Q_t(\psi,A^2\psi)\) has no positivity sign: even when \(\psi\) decreases radially, its second dilation derivative can change sign.

The unconditional normalization bounds imply only bounds on long averages:

\[
\frac{13}{6}\le
\liminf_{T\to\infty}\frac1T\int_{t_0}^{T}k(t)\,dt
\le\limsup_{T\to\infty}\frac1T\int_{t_0}^{T}k(t)\,dt
\le\frac52.
\tag{4}
\]

Here fixed additive constants vanish after division by \(T\). Equation (4) does not assert pointwise bounds with those endpoints.

## Regular variation is convergence of the drift

For every fixed real \(h\), the exact normalizer ratio satisfies

\[
\log\frac{b(e^{-t})}{b(e^{-(t+h)})}
=\int_t^{t+h}k(s)\,ds.
\tag{5}
\]

If \(k(t)\to\kappa\), equation (5) proves regular variation with index \(\kappa\). Conversely, regular variation implies that its right side tends to \(\kappa h\) for every fixed \(h>0\). The uniform derivative bound (3) gives

\[
\left|k(t)-\frac1h\int_t^{t+h}k(s)\,ds\right|
\le\frac12C_\psi' h.
\]

First let \(t\to\infty\), then \(h\downarrow0\). This proves

\[
\boxed{b(a)\text{ is regularly varying with index }\kappa
\quad\Longleftrightarrow\quad k(t)\longrightarrow\kappa.}
\tag{6}
\]

This equivalence uses the Ising family's uniform covariance control and the fixed smooth test. For an arbitrary differentiable regularly varying function, convergence of its logarithmic derivative cannot be assumed.

The [two scalar variance criterion](normalization-flow.md#ratio-limit-and-regular-variation) therefore also forces convergence of the concrete observable \(Q_t(\psi,A\psi)\). If this convergence is established, the lattice infrared and bubble restrictions give \(\kappa\in[9/4,5/2]\), or \(\Delta=3-\kappa\in[1/2,3/4]\).

Write \(b(a)=a^\kappa\ell(1/a)\). Then

\[
\frac{d}{dt}\log\ell(e^t)=\kappa-k(t).
\tag{7}
\]

Consequently the positive constant amplitude required for a nonzero pure-power limit is equivalent to convergence of the improper integral

\[
\int_{t_0}^{\infty}[k(t)-\kappa]\,dt
\quad\text{to a finite real value}.
\tag{8}
\]

Absolute integrability is sufficient, but need not be necessary. Convergence of \(k(t)\) alone is weaker: a correction of order \(1/t\) produces a power of \(\log(1/a)\) in the normalization. Proving finite total variation \(\int|k'(t)|dt<\infty\) would yield the exponent via (6); it still would not automatically yield (8).

## A law convergence criterion

For a real Schwartz test, let

\[
\chi_t(f)=\mathbb E e^{iY_t(f)},\qquad
\mathcal D_t(f)=i\mathbb E\left[e^{iY_t(f)}Y_t(Af-k(t)f)\right].
\tag{9}
\]

Equation (2) gives the exact derivative \(\partial_t\chi_t(f)=\mathcal D_t(f)\). This is a signed expectation of an explicit lattice observable. It is not a thermal response function.

**Sufficient criterion.** Fix a countable dense rational subspace \(D\subset\mathcal S(\mathbb R^3)\). If

\[
\int_{t_0}^{\infty}|\mathcal D_t(f)|\,dt<\infty
\qquad\text{for every }f\in D,
\tag{10}
\]

then the full variance-normalized law converges in strong \(\mathcal S'\), without extraction.

Indeed, (10) makes each characteristic functional value on \(D\) Cauchy. The uniform Schwartz covariance bound extends the unique limiting functional to all tests and makes it continuous at zero. Positivity and normalization pass to the limit. The Schwartz-space Lévy theorem then gives full law convergence; the existing Ising moment theorem gives all mixed moments. Nonzero variance at \(\psi\) is preserved. For every test with integrable drift, including each \(f\in D\), the estimate also controls its characteristic-value error:

\[
|\chi_t(f)-\chi_\infty(f)|
\le\int_t^\infty|\mathcal D_s(f)|\,ds.
\tag{11}
\]

Alternatively, for the mixed moments define

\[
\mathcal D_{n,t}(f_1,\ldots,f_n)
=\sum_{j=1}^n
\mathbb E\left[Y_t(Af_j)\prod_{i\ne j}Y_t(f_i)\right]
-nk(t)\mathbb E\prod_{i=1}^nY_t(f_i).
\tag{12}
\]

This is their exact derivative. Absolute integrability of (12) for every tuple from \(D\) yields unique limiting moments; tightness and moment determinacy give the same full convergence conclusion. All orders, or an equivalent characteristic-functional criterion, are needed here. Convergence of a fourth cumulant by itself does not determine an interacting law.

These criteria identify a plausible quantitative target: a model-specific bound \(|\mathcal D_t(f)|\le C_f e^{-\omega t}\), \(\omega>0\), would give a characteristic-value error \(O(a^\omega)\) for that test. A rate in a metric on laws would require additional uniform control over a determining family. No such estimate is obtained from the present lattice inequalities. It would have to retain cancellations in (9) or (12).

A coarse replacement by \(\mathbb E|Y_t(Af-kf)|\) loses those cancellations and is generally unsuitable: even a scale-invariant random field can have a nonzero random dilation derivative while its law is stationary. Law convergence is the objective; pathwise constancy under the particular lattice coupling is not required.

There is also a necessary, weaker statement. Uniform higher moments and (2)–(3) give a uniform bound on \(\partial_t^2\chi_t(f)\). If \(\chi_t(f)\) converges, its uniformly continuous first derivative must tend to zero. Thus full law convergence implies \(\mathcal D_t(f)\to0\). Vanishing drift alone does not make a function Cauchy: \(\sin(\log(t+1))\) has derivative tending to zero and no limit. This scalar example is a logical distinction, not a constructed Ising field. A proof of asymptotic fixed-point equations must still exclude slow motion among possible limiting laws.

## Positive spectrum does not fix the exponent

For the exact axial correlation \(q(n)=G(ne_1)\), positive transfer spectrum gives

\[
q(n)=\int_{[0,1]}u^n\,d\nu(u),\qquad\nu([0,1])=1.
\tag{13}
\]

The primary source is [Aizenman–Duminil-Copin, Proposition 5.3 and the spectral appendix](https://arxiv.org/pdf/1912.07973v4); the [archived source](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex) permits checking the dimension scope. For the axial measure used here, its total mass is \(q(0)=G(0)=1\).

For Ising, positivity of the transfer operator has an elementary explanation. With finite free transverse section, its matrix is \(T=D K D\), where \(D\) is positive diagonal and

\[
K=\bigotimes_x
\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}.
\]

Each factor has positive eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\) when \(\beta>0\). Normalize by the largest eigenvalue and use the Perron eigenvector to obtain a positive measure on \([0,1]\). Taking the infinite longitudinal limit and then increasing the free transverse section recovers the free-state correlations by monotonicity of finite free correlations and cofinality of the rectangles. Weak compactness of probability measures on \([0,1]\) passes (13) to that limit. Thus positivity of matrix entries is not being confused with positivity of its spectrum.

Equation (13) gives \((-1)^j\Delta^jq(n)\ge0\) and \(q(n+1)/q(n)\) nondecreasing. At criticality the latter tends to one: a limit below one would give exponential decay, contradicting the known polynomial lower bound. But multiplication by distance changes the question. The effective exponent

\[
\alpha_n=-n\log\frac{q(n+1)}{q(n)}
\]

need not be monotone or convergent just because the unmultiplied logarithm decreases to zero.

An explicit positive spectral comparison demonstrates the obstruction. Choose \(1<p<3/2\), \(0<\epsilon<1\), and \(\omega>0\), and define a probability measure on \((0,\infty)\) by

\[
d\mu(s)=Z^{-1}s^{p-1}e^{-s}[1+\epsilon\cos(\omega\log s)]\,ds,
\qquad Z=\Gamma(p)+\epsilon\operatorname{Re}\Gamma(p+i\omega)>0.
\]

Its Laplace transform is

\[
q_*(n)=Z^{-1}(n+1)^{-p}P(\log(n+1)),
\quad
P(v)=\Gamma(p)+\epsilon\operatorname{Re}[\Gamma(p+i\omega)e^{-i\omega v}].
\tag{14}
\]

The positive periodic function \(P\) is nonconstant, and direct expansion gives

\[
-n\log\frac{q_*(n+1)}{q_*(n)}
=p-\frac{P'(\log n)}{P(\log n)}+o(1).
\tag{15}
\]

Thus complete monotonicity permits indefinitely oscillating effective exponents. These are comparison correlations, not those of the specified Ising model. They obey the same polynomial exponent window. They can also be embedded into a stationary nonnegative Gaussian covariance on the cubic lattice by \(G_*(x)=q_*(|x|_1)\), a positive mixture of products \(\prod_i e^{-s|x_i|}\). This preserves coordinate reflection positivity and the axial MMS comparison, and its bubble diverges. Positive spectrum and the coarse lattice estimates therefore do not by themselves supply the needed drift sign.

## Exact finite Ising sign check

Finite graphs cannot disprove a theorem specific to the infinite critical cubic state. They can disprove a proposed sign deduced only from ferromagnetic inequalities valid uniformly over graphs and temperatures. The following witnesses use zero-field nearest-neighbor Ising models with positive unit couplings, so Lee–Yang, GKS, and GHS remain available.

For this check only, use the standard Gaussian smearing \(\psi(x)=e^{-|x|^2/2}\), which is a nonnegative Schwartz test. On the two-site chain \(\{0,e_1\}\), choose \(\beta=\tfrac12\log3\), so \(\rho=\mathbb E\sigma_0\sigma_{e_1}=1/2\). Put \(s=e^{-2t}\) and \(q=e^{-s/2}\). The unnormalized smeared variance is

\[
N(t)=1+q+q^2.
\]

Define a probability on site pairs by weights proportional to \(C_{xy}e^{-sA_{xy}}\), with \(A_{xy}=(|x|^2+|y|^2)/2\). Differentiation gives

\[
k=s\mathbb E A,\qquad
k'=2s\bigl(s\operatorname{Var}A-\mathbb E A\bigr).
\tag{16}
\]

In fact \(N\), as a function of \(s\), is a positive Laplace transform and is completely monotone; \(\log N\) is convex in \(s\). Formula (16) shows precisely why this convexity does not become a sign for the second derivative in logarithmic geometric scale \(t\).

At \(q=1/4\), \(s=4\log2\), the two expectations are \(\mathbb EA=1/7\), \(\operatorname{Var}A=11/147\), and

\[
k'=\frac{2s(11s-21)}{147}>0.
\]

At \(q=1/2\), \(s=2\log2\), they are \(\mathbb EA=2/7\), \(\operatorname{Var}A=13/98\), and

\[
k'=\frac{s(13s-28)}{49}<0.
\]

Both strict signs follow from \(1/2<\log2<1\). Thus geometric log variance is neither universally convex nor universally concave. The dilation ratio is not monotone either:

\[
\frac{N(t+\log\sqrt2)}{N(t)}
=\frac{1+\sqrt q+q}{1+q+q^2}
\]

tends to one at both \(q\downarrow0\) and \(q\uparrow1\), but equals \(4/3\) at \(q=1/4\). These particular reversals involve finite-volume onset and saturation; they do not exclude an additional critical infinite-volume argument.

The normalized fourth cumulant has no universal geometric sign either. Use the bent three-site chain \(\{e_1,e_1+e_2,e_2\}\) at the same temperature. Its Gaussian weights are \((q,q^2,q)\). Since Binder ratios are insensitive to a common scalar, set \(Y=\sigma_1+q\sigma_2+\sigma_3\). Exact enumeration gives

\[
V=\mathbb EY^2=q^2+2q+\tfrac52,
\quad M_4=\mathbb EY^4=q^4+4q^3+15q^2+16q+10.
\]

These polynomials can also be checked without enumeration: put \(U=\sigma_1+\sigma_3\). The free-chain correlations give \(\mathbb E(U\sigma_2)=1\), \(\mathbb EU^2=5/2\), and \(\mathbb EU^4=10\); pointwise \(U^3=4U\). Expanding \((U+q\sigma_2)^2\) and \((U+q\sigma_2)^4\) yields the displayed expressions.

For \(B=3-M_4/V^2\),

\[
\frac{dB}{dq}=
\frac{24q(4q^2+6q-1)}{(2q^2+4q+5)^3},
\quad
B'(1/10)=-\frac{108000}{19902511}<0,
\quad B'(1/2)=\frac{32}{375}>0.
\tag{17}
\]

Since \(dq/dt>0\), Binder is nonmonotone in geometric scale in this fixed model. Thus its boundedness and its sign from Ising inequalities do not alone turn it into a monotone scale functional.

## Why thermal signs and decimation do not close the proof

GKS compares expectations when ferromagnetic couplings or appropriate fields increase. [GHS](https://doi.org/10.1063/1.1665211) gives a field-derivative concavity statement for nonnegative external fields, while [Lee–Yang](https://journals.aps.org/pr/abstract/10.1103/PhysRev.87.410) constrains zeros of the partition function as a function of magnetic field. These are not derivatives in the geometric variable \(t\).

Indeed, even if one rewrites a smeared generating function as a partition function with inhomogeneous field \(h_x=z b(e^{-t})\psi(e^{-t}x)\), its geometric derivative has coefficients

\[
\partial_t h_x=z b(e^{-t})[A\psi(e^{-t}x)-k(t)\psi(e^{-t}x)].
\]

The negative normalization term acts on the plateau, while the radial derivative acts near the outer transition. The field is not being increased componentwise. There is no valid substitution of this derivative into a thermal monotonicity statement without a further argument; the finite Ising examples make that failure concrete.

Block decimation likewise does not preserve the simple pair-coupling parameterization. On a four-leaf nearest-neighbor star, summing over its central spin gives the factor

\[
2\cosh\bigl(\beta(\sigma_1+\sigma_2+\sigma_3+\sigma_4)\bigr).
\]

The coefficient of \(\sigma_1\sigma_2\sigma_3\sigma_4\) in the effective log weight is

\[
J_4^{\mathrm{eff}}
=\frac18\log\cosh(4\beta)-\frac12\log\cosh(2\beta)<0\quad(\beta>0).
\tag{18}
\]

To verify the sign, let \(u=\cosh^2(2\beta)>1\). Then \(\cosh(4\beta)=2u-1<u^2=\cosh^4(2\beta)\). For the same explicit temperature \(\beta=\tfrac12\log3\), the coefficient is \(\tfrac18\log(369/625)\). The star is a finite subgraph of the cubic lattice with unit nearest-neighbor interactions.

The marginal still has the correlation properties inherited from the original Ising measure. The conclusion is only that its effective Hamiltonian contains an interaction with a negative coefficient and is not a ferromagnetic pair Hamiltonian. Repeated decimation cannot be replaced, without proof, by monotone motion in a fixed positive nearest-neighbor coupling coordinate.

## Result of this pass

The concrete scale observable is \(k(t)=Q_t(\psi,A\psi)\). Its convergence is equivalent to regular variation, and an integrable deviation fixes the missing amplitude. The signed characteristic drift (9) or moment drift (12), if integrable, would establish the actual full limit. Spectral positivity, finite-volume ferromagnetic signs, and bare decimation do not presently prove those estimates. The two-site and three-site counterchecks rule out particular universal monotonicity shortcuts; they do not decide the exact critical model.

Independent agents verified the spectral scope, the exact derivative coefficients, the equivalence (6), and the finite Ising witnesses. The Binder values were also checked by an independent eight-state rational enumeration. The decimation coefficient follows directly from its sixteen leaf configurations. A full independent review passed the completed note, with an additional reviewer checking the strong-topology convergence criterion and the necessity of vanishing characteristic drift. Symbolic verification also reproduced both Binder signs and the exact decimation ratio \(369/625\).
