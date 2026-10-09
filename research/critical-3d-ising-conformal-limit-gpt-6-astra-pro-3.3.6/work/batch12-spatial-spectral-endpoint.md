# Batch 12: a reflection-positive endpoint calibration on the lattice

**Unit:** Ising 3.3.6. **Status:** an explicit auxiliary covariance and bounded-spin calibration. Neither law is asserted to be the critical nearest-neighbor Ising law. The original scaling-limit question remains open.

## 1. Statement and scope

Set, on the three-dimensional torus,
\[
\lambda(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad \alpha=\frac34,
\]
\[
K_0(x)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
 e^{ik\cdot x}\lambda(k)^{-\alpha}\,dk,\quad
Z=K_0(0),\quad K(x)=K_0(x)/Z.
\tag{SC1}
\]
The singularity is integrable in dimension three, so \(0<Z<\infty\). This is a normalized discrete fractional Green covariance. No novelty is claimed for that construction. The new use is its exact calibration against the original reflected functional, including its boundary convention.

Use the cube and reflection conventions of [RF1–RF2](batch12-spatial-reflected-flux.md), replacing \(G\) by \(K\). Write \(\chi_K,B_K,q_K,\mathcal F_n(K)\) for the resulting quantities.

**Calibration theorem.** The covariance \(K\) is strictly positive definite on every finite set, positive entrywise, translation invariant, cubic symmetric, and normalized by \(K(0)=1\). It is reflection positive for every coordinate site or bond reflection. It satisfies the real MMS comparisons, the Fourier comparisons and infrared bounds specified below, and
\[
K(x)=A|x|^{-3/2}+O(|x|^{-7/2}),\qquad
|K(x+e_j)-K(x)|\le C(1+|x|)^{-5/2},
\quad A>0.
\tag{SC2}
\]
Consequently, uniformly for real \(R\ge1\) and integers \(n\ge1\),
\[
\chi_K(R)\asymp R^{3/2},\quad
B_K(R)\asymp\log(2+R),\quad
\mathcal F_n(K)\asymp1.
\tag{SC3}
\]
The strict relative susceptibility growth in RF4 fails, and
\[
\frac{\mathcal F_n(K)}{B_K(n)}
\asymp\frac1{\log(2+n)}\longrightarrow0.
\tag{SC4}
\]

There is also a stationary, globally spin-flip symmetric, associated \(\{-1,+1\}\)-valued field with full support on every finite spin configuration and with the same coordinate reflection positivity. Its covariance \(S\) satisfies the same orders in (SC2)–(SC4), the real MMS comparison, and a Fourier infrared bound. This bounded-spin extension is proved in Section 7.

These statements calibrate a specified set of constraints. They do not assert a nearest-neighbor Gibbs specification, uniform conditional finite energy, the full GKS hierarchy, a random-current switching identity, a critical temperature family, or any identification with the actual Ising law. The exact Fourier monotonicity assertions in Section 4 are made for \(K\), not for \(S\).

## 2. Positivity and exact coordinate reflection positivity

The density \(h_K(k)=Z^{-1}\lambda(k)^{-\alpha}\) is positive almost everywhere. For distinct lattice sites \(x_i\) and a nonzero real vector \(a\),
\[
\sum_{i,j}a_i a_jK(x_i-x_j)
=\frac1{(2\pi)^3}\int h_K(k)
 \left|\sum_i a_i e^{ik\cdot x_i}\right|^2dk>0.
\tag{SC5}
\]
A nonzero trigonometric polynomial cannot vanish almost everywhere. This proves strict finite-set positive definiteness. Symmetries follow directly from \(\lambda\).

The Laplace representation
\[
u^{-\alpha}=\frac1{\Gamma(\alpha)}
\int_0^\infty t^{\alpha-1}e^{-tu}\,dt
\]
expresses \(K_0(x)\) as a positive mixture of continuous-time simple random walk kernels. The inverse Fourier transform of \(e^{-t\lambda}\) is
\(\prod_{j=1}^3p_t(x_j)\), where \(p_t\) is the law of the difference of two independent Poisson variables of mean \(t\). Each factor is positive for \(t>0\); hence \(K(x)>0\). The integral is legitimate by the finite diagonal value and the bound
\(\prod_jp_t(x_j)\le\prod_jp_t(0)\), proved in the next section (or by the absolute Fourier bound before integrating). In particular, all off-diagonal entries are at most one by positive definiteness.

For \(0<\alpha<1\), the elementary Stieltjes identity is
\[
u^{-\alpha}=\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty\frac{s^{-\alpha}}{u+s}\,ds.
\tag{SC6}
\]
It follows by substituting \(s=uv\) and evaluating the beta integral. Thus it suffices to prove coordinate reflection positivity for \((\lambda+s)^{-1}\), \(s>0\).

Fix transverse momentum \(q=(k_2,k_3)\), put
\[
D=s+2(1-\cos q_2)+2(1-\cos q_3)>0,\qquad
r_D=\frac{D+2-\sqrt{D(D+4)}}2\in(0,1).
\]
The one-dimensional Fourier coefficient is
\[
\frac1{2\pi}\int_{-\pi}^{\pi}
\frac{e^{ikm}}{D+2-2\cos k}\,dk
=\frac{r_D^{|m|}}{\sqrt{D(D+4)}}.
\tag{SC7}
\]
Indeed, \(r_D+r_D^{-1}=D+2\), and summing the geometric Fourier series on the right gives the left denominator with exactly the displayed prefactor.

Take the half-space \(H=\{x_1\ge0\}\). For site reflection
\(\theta_s(x)=(-x_1,x_2,x_3)\), the form
\(\sum_{x,y\in H}\overline{f(x)}C_s(\theta_sx-y)f(y)\)
for the resolvent covariance \(C_s\) equals the transverse Fourier integral of
\[
\frac1{\sqrt{D(D+4)}}
\left|\sum_{x\in H} f(x)r_D^{x_1}e^{iq\cdot x_\perp}\right|^2.
\]
For bond reflection \(\theta_b(x)=(-1-x_1,x_2,x_3)\), the same expression has the additional factor \(r_D>0\). Both are nonnegative. Integrating in \(s\) with (SC6) proves the assertion for \(K\). The integrals for each finitely supported \(f\) converge absolutely: entrywise \(|C_s(z)|\le C_s(0)\), and the weighted diagonal integral is \(Z<\infty\). Translation and coordinate symmetry cover all coordinate site and bond planes. No off-axis scalar spectral measure is assumed.

## 3. Real-space MMS comparisons

For completeness, the one-dimensional heat-kernel fact used here can be obtained without a special-function asymptotic. A sequence with no internal zero is log-concave precisely when its Toeplitz matrix has nonnegative minors of order two. To see the forward implication, monotonicity of successive ratios implies that a product at two inner indices is at least the product at two outer indices with the same sum; these are exactly those minors. The converse follows by adjacent indices. Products of such Toeplitz matrices preserve nonnegative minors of order two by the Cauchy–Binet formula. For nonnegative summable sequences, apply the formula first to finitely many intermediate indices and then pass to the increasing sum. Therefore convolution preserves log-concavity.

The Poisson sequence \(e^{-t}t^m/m!\), zero for \(m<0\), is log-concave because its successive ratios are \(t/(m+1)\). The reflected sequence is also log-concave. Their convolution \(p_t\) is positive, symmetric, and log-concave on \(\mathbb Z\). It follows that \(p_t(m)\) decreases for \(m\ge0\), and, for integers \(a,b\ge0\),
\[
p_t(a)p_t(b)\ge p_t(a+b)p_t(0).
\tag{SC8}
\]
For example, divide by \(p_t(a)p_t(0)\) and compare the \(b\) successive ratios beginning at \(a\) with those beginning at zero.

Applying (SC8) twice and using coordinate monotonicity gives
\[
p_t(\|x\|_1)p_t(0)^2
\le \prod_{j=1}^3p_t(x_j)
\le p_t(\|x\|_\infty)p_t(0)^2.
\]
Integrating the positive Laplace mixture yields
\[
q_K(\|x\|_1)\le K(x)\le q_K(\|x\|_\infty),
\quad q_K(k+1)\le q_K(k).
\tag{SC9}
\]
The same representation gives monotonicity in each absolute coordinate, a little more than the two norm comparisons. In particular,
\[
K(x)-K(\mathcal R_nx)\ge0\quad(x_1\le n).
\tag{SC10}
\]
Indeed, \(|2n-x_1|\ge|x_1|\) for \(x_1\le n\). Thus all terms of \(\mathcal F_n(K)\) are nonnegative.

## 4. The retained Fourier and coarse critical constraints

The density \(h_K\) is decreasing in each \(|k_j|\in[0,\pi]\), and hence
\[
h_K(k)\le h_K(\|k\|_\infty e_1).
\tag{SC11}
\]
Along the positive axis, \(t^2h_K(te_1)\) is increasing on \(0<t\le\pi\). Indeed,
\[
t^2[2(1-\cos t)]^{-\alpha}
=t^{2-2\alpha}
 \left[\frac{t^2}{2(1-\cos t)}\right]^\alpha,
\]
and \(t/\sin(t/2)\) is increasing on that interval (differentiate and use
\(\sin u-u\cos u\ge0\) for \(0\le u\le\pi/2\)).

If \(\|k\|_1\le\pi\), then
\(\lambda(k)\le2(1-\cos\|k\|_1)\). To verify this, combine coordinates using
\[
(1-\cos(a+b))-(1-\cos a)-(1-\cos b)
=4\sin(a/2)\sin(b/2)\cos((a+b)/2)\ge0
\]
when \(a,b\ge0\) and \(a+b\le\pi\). It follows that
\[
h_K(k)\ge h_K(\|k\|_1e_1)\quad(\|k\|_1\le\pi).
\tag{SC12}
\]
This is stronger than the additive-error lower Fourier comparison used in the retained sliding-scale argument. Since \(\lambda\le12\),
\[
0<h_K(k)\le C/\lambda(k).
\tag{SC13}
\]
The real-space asymptotic proved below also implies the coarse inequalities
\[
\frac{c}{(1+|x|)^2}\le K(x)\le\frac{C}{1+|x|},
\quad
\frac{\chi_K(R)}{\chi_K(r)}
\le C(R/r)^2\quad(R\ge r\ge1).
\tag{SC14}
\]
The constants in these calibration inequalities are positive finite constants. No claim is made that they equal the optimal numerical constants of the physical Ising model.

## 5. Power asymptotic, finite differences, and sums

We give the Fourier estimate explicitly. If a periodic symbol \(a\), smooth away from zero, satisfies
\[
|\partial^m a(k)|\le C_m|k|^{\gamma-|m|}
\]
near zero, with \(\gamma>-3\), its Fourier coefficients are
\(O((1+|x|)^{-3-\gamma})\), provided the symbol is otherwise smoothly cut off. Decompose a neighborhood of zero into annuli of radius \(\rho=2^{-j}\). Scaling and \(N\) integrations by parts bound the coefficient of an annular term by
\[
C_N\rho^{3+\gamma}(1+\rho|x|)^{-N}.
\]
Choose \(N>3+\gamma\). Splitting the geometric sum at \(\rho|x|=1\) proves the estimate. A smooth portion away from zero has arbitrarily fast coefficient decay. This argument applies componentwise to any fixed finite number of derivatives needed below.

Near zero,
\(\lambda(k)=|k|^2+O(|k|^4)\), with differentiated versions of that expansion. For a smooth cutoff \(\eta=1\) near zero,
\[
\lambda(k)^{-\alpha}-\eta(k)|k|^{-2\alpha}
\]
has symbol order \(2-2\alpha=1/2\) near zero. Its coefficients are therefore \(O(|x|^{-7/2})\). The inverse Fourier transform on \(\mathbb R^3\) is
\[
\mathcal F^{-1}(|k|^{-2\alpha})(x)
=\frac{\Gamma((3-2\alpha)/2)}
 {4^\alpha\pi^{3/2}\Gamma(\alpha)}
 |x|^{2\alpha-3},\qquad x\ne0.
\tag{SC15}
\]
This follows by inserting the gamma integral for \(|k|^{-2\alpha}\), transforming the Gaussian, and substituting \(u=|x|^2/(4t)\); it is valid as a tempered distribution and pointwise away from zero. Removing the cutoff changes this transform by an arbitrarily fast decaying term away from zero: all sufficiently high derivatives of
\((1-\eta)|k|^{-2\alpha}\) are integrable, so distributional integration by parts applies to any sufficiently high order. Hence
\[
A=Z^{-1}
\frac{\Gamma((3-2\alpha)/2)}
 {4^\alpha\pi^{3/2}\Gamma(\alpha)}
=\frac{1}{Z(2\pi)^{3/2}}>0
\]
at \(\alpha=3/4\), proving the first assertion of (SC2).

The multiplier for a forward difference is
\((e^{ik_j}-1)\lambda(k)^{-\alpha}\), a symbol of order \(1-2\alpha=-1/2\). The same annular argument proves the second assertion of (SC2), with finite \(x\) absorbed by a larger constant.

Counting lattice annuli, and using the positive asymptotic together with positivity at the finitely many small sites, gives
\[
\sum_{x\in\Lambda_R}K(x)\asymp R^{3/2},
\qquad
\sum_{x\in\Lambda_R}K(x)^2\asymp\log(2+R).
\tag{SC16}
\]
For example, each dyadic annulus at radius \(r\) has order \(r^3\) sites and \(K(x)\asymp r^{-3/2}\). Its first-moment contribution is of order \(r^{3/2}\), and its square contribution is of order one. Summing the annuli proves the claims, including noninteger radii by monotonicity. The same conclusions hold for Euclidean balls.

In particular, for every \(\varepsilon>0\), an inequality
\(\chi_K(R)/\chi_K(1)\ge cR^{3/2+\varepsilon}\) fails as \(R\to\infty\). Thus even the consequence of RF4 with \(r=1\) is false, and
\[
\frac{B_K(R)}{\chi_K(R)^2/R^3}\asymp\log(2+R).
\tag{SC17}
\]

## 6. Exact endpoint calibration of the reflected functional

We now check the original ordered internal-edge functional rather than only a radial surrogate. This calculation is self-contained and uses the same reflection plane and onsite convention as RF2.

For the lower bound at large \(n\), retain the sites
\[
-n/2\le x_1\le -n/4,\qquad
|x_2|,|x_3|\le n/4,
\]
with integer rounding inward, and the single edge \(y=x+e_2\). These sites and edges lie in \(\Lambda_n\), and there are at least \(c n^3\) of them. They satisfy
\[
|x|\le\sqrt{3/8}\,n,\qquad
|\mathcal R_nx|\ge(9/4)n.
\]
The leading term in (SC2), with its uniform error, gives
\[
K(x)-K(\mathcal R_nx)\ge c n^{-3/2}
\]
for sufficiently large \(n\). Also,
\(2(n-y_1)=2(n-x_1)\in[(5/2)n,3n]\), up to harmless integer endpoints, so
\(q_K(2(n-y_1))\ge c n^{-3/2}\). By (SC10), discarded terms are nonnegative. Thus
\[
\mathcal F_n(K)\ge c.
\tag{SC18}
\]

For the upper bound, split \(x_1\le n/2\) and \(x_1>n/2\).
In the first part, \(2(n-y_1)\ge n-2\), so the second factor is at most \(C n^{-3/2}\) for \(n\ge4\). The first difference is at most \(K(x)\), giving a contribution at most
\(C n^{-3/2}\chi_K(n)\le C\).

In the second part put \(h=n-x_1\ge0\).
Telescoping the coordinate difference along the segment from \(x_1\) to \(2n-x_1\), all of whose points have norm at least \(n/2\), gives
\[
K(x)-K(\mathcal R_nx)\le C h n^{-5/2}.
\]
For a permitted neighbor, \(t=n-y_1\ge0\), \(|t-h|\le1\), and
\[
q_K(2t)\le C(1+h)^{-3/2}.
\]
This includes \(t=0\) and uses a fixed enlarged constant when \(h\le1\). There are at most \(C n^2\) sites per slab and six neighbors. The contribution is therefore bounded by
\[
C n^2 n^{-5/2}
\sum_{h=0}^{n}h(1+h)^{-3/2}\le C.
\tag{SC19}
\]
At each of the finitely many small positive \(n\), the edge \(x=0,y=e_2\) gives a strictly positive term: \(K(0)>K(2ne_1)\) by strict positive definiteness, and \(q_K(2n)>0\). All terms are finite. Adjusting constants proves \(\mathcal F_n(K)\asymp1\) for every integer \(n\ge1\), and (SC4) follows.

The simpler endpoint inequality of Duminil-Copin–Panis, Theorem 1.3, is also satisfied in its constant-order form:
\[
q_K(n)
\left[\chi_K(4n)+n\sum_{k=0}^{4n}(k+2)q_K(k)\right]\asymp1.
\tag{SC20}
\]
Indeed, \(q_K(n)\asymp n^{-3/2}\), both bracketed contributions are of order \(n^{3/2}\), and
\(\sum_{k\le4n}(k+2)q_K(k)\asymp n^{1/2}\).
The critical bubble divergence, including a logarithmic lower bound, is satisfied as well. Thus the numerical reflected inequality itself, together with the listed spectral and real-space properties, does not force a positive normalized ratio.

## 7. A bounded-spin, associated, reflection-positive extension

Let \(Z_x\) be the centered Gaussian field with covariance \(K\), and define
\(\sigma_x=\operatorname{sign}Z_x\); the event \(Z_x=0\) has probability zero. Positive definiteness supplies consistent finite-dimensional Gaussian laws and hence the field. Every finite covariance matrix is nonsingular by (SC5), so every finite orthant has positive probability. The spin field is translation invariant, cubic symmetric, globally spin-flip symmetric, and has full finite-pattern support.

We first verify reflection positivity of the Gaussian law from the covariance form already proved. For a finite collection of sites in a reflected half-space, write \(A\) for their covariance matrix and \(B\) for their covariance with the reflected collection. Then \(B\) is positive semidefinite. For characters with real coefficients \(a,b\),
\[
\mathbb E\left[e^{-ia\cdot Z_{\mathrm{ref}}}
e^{ib\cdot Z_{\mathrm{plus}}}\right]
=e^{-a^TAa/2}e^{-b^TAb/2}e^{a^TBb}.
\tag{SC21}
\]
The kernel \(e^{a^TBb}\) is positive definite on coefficient vectors: expand its exponential in nonnegative multiples of tensor powers of the positive kernel \(a^TBb\). Multiplication by the two diagonal factors preserves positivity. Finite linear combinations of characters are dense in the finite-dimensional Gaussian \(L^2\) space (an orthogonal function would define a finite signed measure with zero Fourier transform). Cauchy–Schwarz extends the reflected form continuously to that space. This proves reflection positivity for every bounded cylinder function. The local sign map commutes with reflection, so the spin law inherits it, for both site and bond reflections.

The Gaussian field is associated because its covariance entries are nonnegative. Here is the needed argument. For two copies with covariance block matrix
\[
\begin{pmatrix}K&tK\\tK&K\end{pmatrix},\qquad0\le t\le1,
\]
and smooth bounded increasing functions \(f,g\) on finite coordinate sets, Gaussian integration by parts gives
\[
\frac{d}{dt}\mathbb E[f(Z)g(W)]
=\sum_{i,j}K_{ij}\,
\mathbb E[(\partial_i f)(Z)(\partial_j g)(W)]\ge0.
\tag{SC22}
\]
The block matrix is positive semidefinite, for example using
\(W=tZ+\sqrt{1-t^2}Z'\). The derivative formula follows by differentiating the Gaussian characteristic function; the two cross-covariance blocks cancel the usual factor \(1/2\). Approximation and dominated convergence extend the resulting inequality from \(t=0\) to \(t=1\), first to bounded increasing functions and then through the coordinatewise increasing sign map. Hence the bounded-spin field is associated.

For a bivariate standard Gaussian with correlation \(u\in[0,1]\), its representation by two independent Gaussian coordinates and the uniform angle of that pair give the orthant formula
\[
\mathbb E[\operatorname{sign}Z_0\operatorname{sign}Z_x]
=\frac2\pi\arcsin u.
\]
Therefore the spin covariance is
\[
S(x)=\frac2\pi\arcsin K(x).
\tag{SC23}
\]
The angular derivation amounts to measuring the two sign-disagreement sectors of total angle \(2\arccos u\), giving disagreement probability \(\arccos u/\pi\). The expression in (SC23) follows.

Since arcsine is increasing, (SC9) and coordinate monotonicity transfer to \(S\). For large \(|x|\),
\[
S(x)=\frac2\pi K(x)+O(K(x)^3)
=\frac{2A}{\pi}|x|^{-3/2}+O(|x|^{-7/2}).
\]
Its coordinate finite differences are \(O((1+|x|)^{-5/2})\), by the mean value theorem where \(K\) is small, with finitely many remaining sites absorbed into the constant. Repeating the elementary sum and reflected-edge estimates in Sections 5–6 proves
\[
\chi_S(R)\asymp R^{3/2},\quad
B_S(R)\asymp\log(2+R),\quad
\mathcal F_n(S)\asymp1.
\tag{SC24}
\]

Finally \(H(x)=S(x)-(2/\pi)K(x)\) satisfies
\(0\le H(x)\le C K(x)^3\); this follows from the continuous bounded ratio
\((\arcsin u-u)/u^3\) on \(0\le u\le1\), with its limit at zero.
Since \(K(x)^3\) is summable, \(H\in\ell^1\), so the spectral density of \(S\) is
\[
h_S(k)=\frac2\pi h_K(k)+\widehat H(k),\qquad
0\le h_S(k)\le C/\lambda(k)\quad\text{a.e.}
\tag{SC25}
\]
The nonnegativity follows from the positive definiteness of a covariance; the upper bound follows from boundedness of \(\widehat H\), (SC13), and \(\lambda\le12\). This does not prove the exact monotonicity of \(t^2h_S(te_1)\) or the pointwise Fourier comparisons (SC11)–(SC12), and none is asserted.

## 8. What is and is not excluded

The covariance \(K\) satisfies the exact spectral monotonicities used by the retained sliding-scale argument, both types of coordinate reflection positivity, strict finite-set positive definiteness, entrywise positivity, real MMS comparisons, the coarse real and Fourier infrared bounds, the coarse Simon-type lower decay bound, the sharp \(R^2\) sliding upper growth bound, logarithmic bubble growth, and a positive constant lower bound for the original reflected functional. Nonetheless it has precisely the endpoint susceptibility order and a vanishing normalized reflected ratio.

The sign field additionally supplies bounded Ising-valued coordinates, full finite-pattern support, association, and reflection positivity at the law level while retaining the endpoint orders and native reflected inequality. Full GKS or random-current identities are not consequences of the association proved here. Neither construction supplies a nearest-neighbor Ising Gibbs law or its temperature-dependent sharpness criterion. The fact that a particular numerical consequence of those structures holds for these examples does not supply the structures themselves.

The actual critical susceptibility may grow strictly faster than this calibration. The result is an insufficiency statement for precisely the enumerated inputs, not a counterexample to RF4 for the actual model and not a refutation of the original conformal-limit problem. Combined with the actual-model theorem RF1–RF21, it identifies a concrete missing estimate: a positive lower bound for the normalized reflected flux that uses further physical information.

## 9. Provenance and review boundary

The discrete fractional covariance, its Laplace and Stieltjes representations, and Gaussian sign construction are standard constructions; the proofs needed here are provided in full, so no unverified literature statement about fractional fields or association is adopted. The comparison target is the fixed Duminil-Copin–Panis version [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorems 1.2–1.3. The spectral comparison target is Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Propositions 5.1–5.4, in the limited scope already reconstructed in Batch 11 and RF Section 2.

This manuscript claims a newly checked calibration of those inputs and of the exact reflected-edge functional. It does not claim a new general fractional-field construction. All assertions SC1–SC25, including the auxiliary bounded-spin extension and every stated omission of an unproved property, require a separate complete nonparticipant review.
