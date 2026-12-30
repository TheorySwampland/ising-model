# Critical quadratic tilt and the Lee–Yang zero spectrum

Research record, 2026-10-08. Route: complex zero spectrum → backward heat flow / rank-one Curie–Weiss perturbation. The exact target remains the specified infinite-volume free critical nearest-neighbor Ising model on \(\mathbb Z^3\), with a fixed pure-power normalization, full-mesh convergence of every Schwartz mixed moment, a non-Gaussian limit, OS reconstruction, and complete Möbius covariance. This note proves a finite-observable estimate and a conditional transfer. It does not prove any of the missing critical three-dimensional estimates.

## Status

For an actual symmetric variance-one Lee–Yang observable \(X\) admitting (3), set
\[
D=3-\mathbb E X^4,\qquad H=\mathbb E e^{X^2/2}.
\]
The main exact result is
\[
\boxed{\quad
c_-D^{-1/4}\le H\le c_+D^{-1/4},\qquad
c_-=\frac{\Gamma(1/4)24^{1/4}}{2\sqrt{2\pi}},\quad
c_+=\frac32\,3^{1/4}.
\quad}
\tag{1}
\]
The convention at \(D=0\) is \(H=\infty\). Both constants are sharp for the class of actual symmetric variance-one Lee–Yang probability laws admitting (3). The lower constant is already approached by sums of independent Ising spins. The upper extremizer constructed below is an actual probability law; it is not asserted to be a limit of the prescribed cubic Ising model, or even of finite Ising graphs.

The estimate gives a critical rank-one free-energy certificate for non-Gaussianity of the **unperturbed** observable. It also proves that this certificate is quantitatively equivalent to the existing fourth-cumulant condition. Thus the heat-flow correspondence is a change of accessible observable, not a new mechanism establishing the critical three-dimensional bound.

The literature already contains the Curie–Weiss perturbation and two-sided constant-order estimates in terms of the fourth cumulant: Camia–Jiang–Newman, *Ising model with Curie–Weiss perturbation*, arXiv:2111.05146v2, Lemma 3 and equations (43)–(46). In the normalization used here, that lemma gives the same lower constant \(c_-\) and the upper constant \(72^{1/4}\sqrt\pi/2\). The refinement established here is the optimal canonical-product upper envelope, its smaller sharp constant \(c_+\), and the crossover below, together with an exact statement of scope for the original-model source. No priority claim is made beyond the material actually compared.

## Source and peer comparison

The full local `ENTRY.md`, `input/problem.md`, `input/README.md`, and the repository `AGENTS.md` were read before developing this route. No other unit was used to choose the first candidate. After the independent compact-spectrum candidate was formed, the following actual proofs were read at the fixed repository snapshot
\[
\mathtt{c9944366f9ac6b5638989af62821d8ec0cfbe0e9}.
\]

- [Ising 3.3.2, Lee–Yang coordinates](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lee-yang-coordinates.md) already proves compact spectral coordinates including Gaussian mass escape, scalar and full-field convergence criteria, quantitative finite-zero approximation, and a scale-response budget.
- [Ising 3.3.5, Lee–Yang certificate](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md) already proves the exact non-Gaussian/fourth-deficit/first-zero equivalence for actual field limits and carefully preserves the source normalization.
- [Ising 3.3.2, positive-tail mass remainder](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-tail-lee-yang-mass-bound.md) already shows why lower tails and high-zero mass do not prevent low zeros from escaping.
- [Baseline unit, boundary regression obstruction](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit/work/boundary-regression-obstruction.md) already gives a stronger finite-cell obstruction than the independently considered oscillatory boundary toy model. It includes all boundary species and an induced nearest-neighbor finite cell. That toy candidate was therefore stopped rather than developed as new progress.

The first compact-spectrum candidate was redundant with the first item. The present calculation uses its canonical normalization, but the inequality proof below is complete and does not use an unverified critical-model estimate from another unit.

Primary literature checked:

1. C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, Commun. Math. Phys. **41**, 1–9 (1975), [DOI](https://doi.org/10.1007/BF01608542), [paper PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). The canonical product is the classical input. The direct PDF fetch timed out in this run; its exact product statement was checked through Theorem 2 and equations (39)–(41) of the primary paper in item 2, and compared with the peer proof above. This is not represented as a fresh complete audit of Newman's paper.
2. F. Camia, J. Jiang, C. M. Newman, *Ising model with Curie–Weiss perturbation*, [arXiv:2111.05146v2](https://arxiv.org/html/2111.05146v2), J. Stat. Phys. **188**, 5 (2022), [DOI](https://doi.org/10.1007/s10955-022-02935-1). Equations (6)–(7) define the perturbation; Theorem 2 gives the canonical product; Lemma 3 bounds the related density and the tilt normalizer. Theorem 1 concerns the perturbed model in specified regimes, not the unperturbed critical three-dimensional model.
3. C. M. Newman, W. Wu, *Lee–Yang Property and Gaussian Multiplicative Chaos*, [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3). Used to check that Lee–Yang closure and tail issues are established structures; no Gaussian multiplicative chaos assertion is transferred to Ising.
4. J. Jiang, C. M. Newman, *Thermodynamic limit of the first Lee–Yang zero*, [arXiv:2210.03602](https://arxiv.org/pdf/2210.03602). Qualitative collapse of the unnormalized first zero does not supply the normalization-dependent bound needed here. No rate from this paper is assumed.

All these web sources were accessed on 2026-10-08. The complete proofs below are the source for the new displayed inequalities; bibliographic citation is not a substitute for the derivation.

## Exact Ising object

Let a finite zero-field Ising system have dimensionless pair couplings \(K_{xy}\ge0\), and let \(w_x\ge0\) be a nonzero source. Set
\[
S_w=\sum_xw_x\sigma_x,\qquad V=\mathbb E S_w^2>0,
\qquad X=\frac{S_w}{\sqrt V}.
\tag{2}
\]
The weighted Lee–Yang theorem puts all zeros of \(M(z)=\mathbb E e^{zX}\) on the imaginary axis. Its paired canonical product, or that of any actual variance-one weak limit with the Ising exponential-moment envelope, is
\[
M(z)=e^{gz^2/2}\prod_{j\ge1}\left(1+\frac{p_jz^2}{2}\right),
\qquad p_j>0,\quad g\ge0,\quad g+\sum_jp_j=1.
\tag{3}
\]
Zero multiplicity is included in the list. The list may be empty, finite, or infinite. A finite-support Ising source is bounded, so its exponential-type mgf has \(g=0\); the allowance \(g>0\) is needed for weak limits. Formula (3) is asserted only for actual probability laws. An arbitrary list satisfying its algebraic constraints need not define a probability law.

For the free infinite-volume Ising state, the same finite-source statement follows by taking free-boundary boxes to infinity with the source held fixed. The source is bounded, so its mgfs converge locally uniformly and preserve the Lee–Yang property. For a fixed lattice scale and nonnegative Schwartz source, the coefficients are absolutely summable. Finite-source truncation then converges in the uniform norm of random variables, giving the same result. None of these statements allows a moving-volume limit to be exchanged with the scaling limit without proof.

Expansion at zero gives
\[
Q:=\sum_jp_j^2=\frac D3,\qquad D=-\kappa_4(X)=3-\mathbb E X^4.
\tag{4}
\]
Indeed, the coefficient of \(z^4\) in \(\log M\) is \(-\sum_jp_j^2/8\), and \(4!/8=3\). In particular, \(D\ge0\). Since \(\mathbb E X^4\ge(\mathbb E X^2)^2=1\), every actual law has \(D\le2\). If \(D=0\), every \(p_j=0\), so \(g=1\) and \(X\) is standard Gaussian.

## Product envelope

Define
\[
\psi(u)=u-\log(1+u),\qquad u\ge0.
\]
Its elementary integral representation is
\[
\frac{\psi(u)}{u^2}=\int_0^1\frac{s}{1+us}\,ds,
\tag{5}
\]
with the value \(1/2\) at zero. Consequently \(\psi(u)/u^2\) is nonincreasing, and \(0\le\psi(u)\le u^2/2\).

Assume \(Q>0\), and write \(r=\sqrt Q\). Each \(p_j\le r\). For \(a\ge0\), monotonicity in (5) gives
\[
\psi(ap_j)\ge\frac{p_j^2}{Q}\psi(ar).
\]
Summing and using \(\sum_jp_j^2=Q\),
\[
\psi(ar)\le\sum_j\psi(ap_j)\le\frac{a^2Q}{2}.
\tag{6}
\]
The sums converge because of the upper bound. In (3), put \(a=t^2/2\) and use the variance sum to cancel the quadratic Gaussian term. Then
\[
e^{-t^2/2}M(t)=\exp\left[-\sum_j\psi\left(\frac{p_jt^2}{2}\right)\right].
\]
Equation (6) proves the pointwise sandwich
\[
\boxed{\quad
\exp\left(-\frac{Qt^4}{8}\right)
\le e^{-t^2/2}M(t)
\le\left(1+\frac{rt^2}{2}\right)e^{-rt^2/2}.
\quad}
\tag{7}
\]
This upper envelope is stronger than just retaining the first root: the parameter is the \(\ell^2\) norm of the whole zero-mass list, not a potentially much smaller largest mass. It follows from the product structure without any ordering, coupling derivative, or monotonicity assumption on higher cumulants.

## Critical tilt theorem

For every real random variable \(X\), Tonelli's theorem and the elementary Gaussian integral give, with infinity allowed,
\[
\mathbb E e^{X^2/2}
=\frac1{\sqrt{2\pi}}\int_{\mathbb R}e^{-t^2/2}M(t)\,dt.
\tag{8}
\]
All integrands are nonnegative, so finiteness need not be assumed before this identity is used.

For \(D>0\), integrate (7). Its lower integral is
\[
\frac1{\sqrt{2\pi}}\int_{\mathbb R}e^{-Dt^4/24}\,dt
=\frac{\Gamma(1/4)24^{1/4}}{2\sqrt{2\pi}}D^{-1/4}.
\]
The upper integral is
\[
\frac1{\sqrt{2\pi}}\int_{\mathbb R}
\left(1+\frac{rt^2}{2}\right)e^{-rt^2/2}\,dt
=\frac{3}{2\sqrt r}
=\frac32\,3^{1/4}D^{-1/4}.
\]
This proves (1), including finiteness. For \(D=0\), the law is standard Gaussian, and (8) has constant integrand \(1/\sqrt{2\pi}\), so \(H=\infty\).

Equivalently,
\[
\boxed{\quad
\frac{3\Gamma(1/4)^4}{8\pi^2}\,H^{-4}
\le D\le\frac{243}{16}\,H^{-4}.
\quad}
\tag{9}
\]
The statement with a **uniform** bound is particularly useful. For any collection of actual variance-one Lee–Yang laws,
\[
\sup_\alpha H_\alpha<\infty
\quad\Longleftrightarrow\quad
\inf_\alpha D_\alpha>0.
\tag{10}
\]
Likewise \(H_\alpha\to\infty\) if and only if \(D_\alpha\to0\). Thus the endpoint quadratic-exponential moment measures the non-Gaussian deficit with a universal fourth-power conversion.

This is stronger than the simple qualitative fact that Gaussian weak convergence forces the unbounded observable \(e^{X^2/2}\) to have diverging expectations. It is also more restrictive than generic sub-Gaussian moment control: the standard estimate \(M(t)\le e^{t^2/2}\) alone supplies no finite bound for (8).

## Sharpness

### Lower constant

Let
\[
X_N=N^{-1/2}\sum_{j=1}^N\epsilon_j
\]
for independent symmetric signs. This is a genuine finite zero-field ferromagnetic Ising system with zero pair couplings. It is not the target critical cubic system. Here
\[
M_N(t)=\cosh(t/\sqrt N)^N,\qquad D_N=\frac2N.
\]
Use (8), put \(t=N^{1/4}u\), and expand at each fixed \(u\):
\[
N\log\cosh(uN^{-1/4})-\frac{\sqrt N\,u^2}{2}
\longrightarrow-\frac{u^4}{12}.
\]
The upper bound in (7), with \(Q_N=2/(3N)\), supplies after this substitution the integrable majorant
\[
\left(1+\frac{\sqrt{2/3}\,u^2}{2}\right)
e^{-\sqrt{2/3}\,u^2/2},
\]
independent of \(N\). Dominated convergence therefore gives
\[
\mathbb E e^{X_N^2/2}\sim
\frac{\Gamma(1/4)12^{1/4}}{2\sqrt{2\pi}}N^{1/4}
=c_-D_N^{-1/4}.
\tag{11}
\]
The lower constant cannot be increased even within the finite Ising class with nonnegative couplings.

### Upper constant

Choose \(0<p\le2/3\), put \(g=1-p\), and let \(\varphi_g\) be the centered Gaussian density of variance \(g\). The density
\[
f_p(x)=\varphi_g(x)\left[1-\frac{p}{2g}+\frac{px^2}{2g^2}\right]
\tag{12}
\]
is nonnegative, integrates to one, and has mgf
\[
M_p(z)=e^{gz^2/2}\left(1+\frac{pz^2}{2}\right).
\]
For example, this follows from \(f_p=\varphi_g+(p/2)\varphi_g''\) and integration by parts. The constant term in the bracket is nonnegative exactly for \(p\le2g\), which is the stated restriction. This is an actual symmetric Lee–Yang probability law of variance \(g+p=1\), with \(D=3p^2\).

There is just one positive zero mass, so equality holds in the lower bound in (6), which induces equality in the upper bound in (7). More explicitly,
\[
\mathbb E_{f_p}e^{X^2/2}=\frac{3}{2\sqrt p}=c_+D^{-1/4}.
\tag{13}
\]
Thus \(c_+\) is sharp over actual Lee–Yang laws. An Ising realization of (12) is not needed for the universal theorem and has not been established here. Therefore sharpness **within finite Ising graphs** is claimed only for the lower constant.

## Finite-source crossover

The same proof gives a quantitative crossover for
\[
H_s=\mathbb E e^{sX^2/2},\qquad 0\le s\le1,
\]
without a new probabilistic assumption. Assume \(D>0\), put \(r=\sqrt{D/3}\), and let
\(b_s=1-s+sr\). Apply (7) with \(t\) replaced by \(\sqrt{s}\,t\), keeping the uncancelled Gaussian term in (8). The resulting exact bounds are
\[
\boxed{\quad
\frac1{\sqrt{2\pi}}\int_{\mathbb R}
\exp\left[-\frac{(1-s)t^2}{2}-\frac{Ds^2t^4}{24}\right]dt
\le H_s
\le\frac{1-s+\frac32 sr}{(1-s+sr)^{3/2}}.
\quad}
\tag{14}
\]
They include \(s=0\), where both sides equal one, and \(s=1\), where they recover (1). In particular, the Bernoulli case \(D=2\) is included; no small-deficit assumption was made. If \(D=0\), the law is standard Gaussian, so separately \(H_s=(1-s)^{-1/2}\) for \(0\le s<1\) and \(H_1=\infty\).

For \(s>0\), define
\[
\eta=\frac{1-s}{s\sqrt D},\qquad
F(\eta)=\frac1{\sqrt{2\pi}}\int_{\mathbb R}e^{-\eta u^2/2-u^4/24}\,du,
\qquad
U(\eta)=\frac{\eta+\sqrt3/2}{(\eta+1/\sqrt3)^{3/2}}.
\]
Then (14) is equivalently
\[
D^{-1/4}s^{-1/2}F(\eta)
\le H_s\le
D^{-1/4}s^{-1/2}U(\eta).
\tag{15}
\]
The functions satisfy \(F(0)=c_-\), \(U(0)=c_+\), and
\(F(\eta)\sim U(\eta)\sim\eta^{-1/2}\) as \(\eta\to\infty\). The latter statement follows for \(F\) by the substitution \(u=v/\sqrt\eta\) and dominated convergence; it is immediate for \(U\).

A simpler uniform comparison, obtained by restricting the lower integral to
\(|t|\le(1-s+s\sqrt D)^{-1/2}\), is
\[
\boxed{\quad
\sqrt{\frac2\pi}e^{-13/24}(1-s+s\sqrt D)^{-1/2}
\le H_s\le
\frac32\,3^{1/4}(1-s+s\sqrt D)^{-1/2}.
\quad}
\tag{16}
\]
For the upper bound, \(b_s\ge(1-s+s\sqrt D)/\sqrt3\) and the numerator of (14) is at most \(3b_s/2\). On the lower integration interval, the quadratic exponent is at most \(1/2\) and the quartic exponent at most \(1/24\). This proves the displayed constants for the whole range.

Thus the crossover occurs at \(1-s\) of order \(\sqrt D\). Specifically, for \(s=1-\lambda\sqrt D\ge0\), \(\lambda\ge0\), (15) applies with \(\eta=\lambda/s\). Along any sequence \(D\to0\) and fixed \(\lambda\), the lower and upper rescaled envelopes converge to \(F(\lambda)\) and \(U(\lambda)\). A single universal crossover function for all Lee–Yang laws is **not** asserted. Independent-spin sums approach the lower envelope; the single-root probability law (12) attains the upper envelope for every \(s\). Their different functions exhibit the residual spectral shape dependence.

## Exact heat-flow interpretation

For the source (2), define the unnormalized two-parameter function
\[
F_s(z)=\mathbb E\exp\left(zX+\frac{sX^2}{2}\right),
\qquad s\ge0.
\tag{17}
\]
Because \(X\) is bounded for a finite source, all derivatives can be taken under the expectation, and
\[
\partial_sF_s=\frac12\partial_z^2F_s.
\tag{18}
\]
At imaginary source \(z=it\), this is a backward heat equation in \(t\), the elementary de Bruijn–Newman type correspondence. It is exact; no continuum approximation is involved.

Under the tilted law \(d\mu_s=F_s(0)^{-1}e^{sX^2/2}d\mu\), the added pair coupling is
\[
K_{xy}\longmapsto K_{xy}+\frac{s w_xw_y}{V}\qquad(x<y).
\tag{19}
\]
The diagonal terms are a constant in the Hamiltonian. Every added pair coupling is nonnegative. Weighted Lee–Yang therefore continues to hold. The perturbation is long-range on the source support: it is not part of the fixed nearest-neighbor model in the problem.

Let \(M_s(z)=F_s(z)/F_s(0)\), \(L_s=\log M_s\) near zero, and \(V_s=\mathbb E_sX^2\). Equation (18) gives
\[
\partial_sL_s(z)=\frac12\left[L_s''(z)+(L_s'(z))^2-V_s\right].
\tag{20}
\]
Differentiating the variance directly,
\[
\partial_sV_s=\frac12\left(\mathbb E_sX^4-V_s^2\right)
=V_s^2+\frac12\kappa_{4,s}(X)
=V_s^2\left(1-\frac{D_s}{2}\right),
\tag{21}
\]
where \(D_s=3-\mathbb E_sX^4/V_s^2\). Since \(0\le D_s\le2\),
\[
0\le\partial_sV_s\le V_s^2.
\]
For \(s<1\) and \(V_0=1\), this only gives \(V_s\le(1-s)^{-1}\) and \(F_s(0)\le(1-s)^{-1/2}\). It becomes singular precisely at the endpoint \(s=1\). Bound (1) resolves that endpoint in terms of the existing fourth-cumulant deficit; the heat equation itself does not estimate the deficit.

If desired, the reciprocal equation reads
\[
\frac1{V_s}=1-s+\frac12\int_0^sD_u\,du.
\tag{22}
\]
It is an exact variance sum rule along the **modified** model. A positive integral along this artificial coupling path must not be substituted for a lower bound on the original \(D_0\).

## Original-model transfer and remaining gap

Fix a nonzero nonnegative compact smooth or Schwartz probe \(f\), and use the exact free critical infinite-volume state of the problem. Set
\[
S_a(f)=\sum_xf(ax)\sigma_x,\quad
V_a(f)=\mathbb ES_a(f)^2,\quad
X_a(f)=\frac{S_a(f)}{\sqrt{V_a(f)}}.
\]
For every sufficiently small \(a>0\), the sampled source is nonzero: \(f\) is positive on an open set that eventually contains sampled lattice points. On this range \(V_a(f)>0\), these are bounded positive-source variables, and (1)–(10) apply. In particular, choosing \(a_0\) in this range,
\[
\sup_{0<a<a_0}\mathbb E\exp\left(\frac{S_a(f)^2}{2V_a(f)}\right)<\infty
\tag{23}
\]
is equivalent to a uniform positive standardized fourth deficit for that same probe. The expectation in (23) is taken in the **original** state; its interpretation as a partition-function ratio is optional.

If an actual field subsequence has a nonzero limiting variance for \(f\) and its moments converge, (23) makes that limit non-Gaussian. For a full-mesh field limit, the same condition gives the requested non-Gaussian witness. Conversely, a non-Gaussian limit on this probe makes the standardized deficit eventually positive, and (1) then bounds the quadratic tilt uniformly along the converging range.

Neither (23) nor its fourth-deficit equivalent is proved for the fixed critical three-dimensional model. The finite-source bound \(|S_a|\le\sum_x|f(ax)|\) gives only a diverging upper bound after standardization, and ordinary sub-Gaussian bounds hold strictly below the endpoint \(s=1\). Equation (21) does not close there without new information. The existing Curie–Weiss perturbation theorem studies a different law, and cannot fill this gap.

All quantities in (23) are invariant under rescaling the raw source followed by standardization. Therefore they do not determine the exponent \(\Delta_\sigma\), rule out slowly varying normalization factors, identify the two-point amplitude, prove full-mesh uniqueness, construct a stress tensor, or yield special conformal covariance.

## Failed transfer

The independent-spin example (11) makes the danger explicit. Its unperturbed standardized field variable is asymptotically Gaussian and \(D_N\to0\), while its endpoint tilt normalizer diverges like \(N^{1/4}\). The tilt adds exactly the critical Curie–Weiss interaction
\[
\exp\left[\frac1{2N}\left(\sum_{j=1}^N\epsilon_j\right)^2\right].
\]
That modified model has a non-Gaussian quartic limit under the appropriate \(N^{3/4}\) magnetization scale; this behavior is the classical mechanism included in Camia–Jiang–Newman. It is produced by the added interaction and cannot be transferred to the unperturbed Gaussian limit. The partition ratio and variance change must be controlled before a tilt can be removed.

Likewise, spectral information on individual positive sources gives no uniform approximation of a full microscopic boundary conditional predictor by the algebra generated by coarse boundary spin fields. The peer finite-cell proof linked above already demonstrates this failure with exact conditional independence, reflection positivity, all mixed Gaussian limits, and vanishing macroscopic fourth cumulants. A stronger uniform trace or information-capture estimate for the fixed cubic geometry remains a separate input.

The productive stopping point for this route is therefore (1), with its proof and exact original-measure interface. Additional zero reparameterizations, heat-flow identities, or fixed-moment checks should not be pursued without a proposed estimate on the original critical source or a new geometric comparison.
