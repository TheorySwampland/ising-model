# Actual boundary even response: adoption review

Date: 2026-10-07. The complete peer proof and its complete independent review pass this audit. The adopted results are the general actual-boundary odd-to-even comparison, the exact actual infinite-plane projection identity, and the quadratic plane-response bound, including its fixed-shape all-scale consequence. They supply no strict normalized four-point deficit.

## Reviewed input

The pinned peer commit is 902ef49686749aa4fd7dbe0a9d89c94c959ef4f7. At integration HEAD ee4d77e709bd6e716fd92344abbfcbda62beb819, both files below and the two inherited inputs were unchanged; the working tree was clean when checked.

| Input | Fixed version | Reading scope |
| --- | --- | --- |
| [Even response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md) | [Pinned main proof](https://github.com/TheorySwampland/ising-model/blob/902ef49686749aa4fd7dbe0a9d89c94c959ef4f7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md) | Complete, including the final §6.4. |
| [Peer review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-even-response.md) | [Pinned review](https://github.com/TheorySwampland/ising-model/blob/902ef49686749aa4fd7dbe0a9d89c94c959ef4f7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-even-response.md) | Complete. |

The main and review blobs are respectively 0e0c5303950b847330c310bd8cc899750a50c54d and 883a856a25954896db14a5e6015f8f1c7d44a8e9. For the scale consequence, [clustering.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/clustering.md) §§1–2 and [variance-field.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/variance-field.md) §3 were also read and reconstructed. This is scoped adoption, not certification of the peer's entire research unit.

## General boundary comparison

Take a finite zero-field two-body ferromagnet with vertex partition \(D\cup B\cup O\), no \(D\)–\(O\) edge, and nonnegative finite linear sources \(M_1,M_2\) in \(D\). All conditional means below use the original marginal of \(\sigma_B\). Write
\[
V_i=E M_i^2>0,\quad C=E M_1M_2,\quad
m_i=E[M_i\mid\sigma_B],\quad r_i=E m_i^2,\quad R_{12}=E m_1m_2,
\]
\[
u=E[M_1M_2-C\mid\sigma_B],\quad Q=E u^2,\quad
\alpha_i=r_i/V_i,\quad \vartheta=\sqrt{\alpha_1\alpha_2}.
\]
The actual boundary weight is proportional to \(\psi_B Z_D Z_O\). Drawing an extra independent interior conditional on that same boundary leaves an inverse \(Z_D\) in the joint weight. Treating this corrected replica law as an ordinary ferromagnet would be invalid; the proof never does so.

Let \(c(\tau)=\operatorname{Cov}(M_1,M_2\mid\sigma_B=\tau)\), and let \(c_0\) be the two-source covariance in the isolated zero-field free graph induced by \(D\). Conditional FKG and DSS Corollary 1.3 give \(0\le c(\tau)\le c_0\), including mixed-sign induced fields and repeated source indices. Zero-field GKS gives \(C\ge c_0\). Hence, with \(d=c_0-c\), \(\delta=Ed\), and \(Y=m_1m_2\),
\[
0\le d\le c_0,\qquad
\delta=R_{12}-(C-c_0)\in[0,R_{12}],\qquad
u=(Y-R_{12})-(d-\delta).
\]
Thus \(\operatorname{Var}d\le\delta(c_0-\delta)\), and the \(L^2\) triangle inequality proves the peer's exact loss-based bound
\[
\sqrt Q\le\sqrt{\operatorname{Var}(m_1m_2)}
                 +\sqrt{\delta(c_0-\delta)}.
\]
This is an averaged loss statement. It does not require or imply \(d(\tau)\le|m_1(\tau)m_2(\tau)|\).

Unconditional GHS gives \(E e^{tM_i}\le e^{t^2V_i/2}\); conditional Jensen gives the same marginal bound for \(m_i\), averaged over the actual boundary law. For \(Z=|m_1m_2|/\sqrt{V_1V_2}\),
\[
EZ\le\vartheta,\qquad P(Z>z)\le4e^{-z/2},\qquad
EZ^2\le L\vartheta+(8L+32)e^{-L/2}.
\]
The last inequality integrates \((2z-L)P(Z>z)\) over \(z>L\). Choosing \(L=2\log(4/\vartheta)\), and using \(\operatorname{Var}d\le V_1V_2\vartheta\), proves
\[
\boxed{\frac{Q}{V_1V_2}\le
\min\!\left\{1+\frac{C^2}{V_1V_2},
\ \vartheta\big[\sqrt{6\log(4/\vartheta)+8}+1\big]^2\right\}.}
\]
The first alternative is conditional Jensen followed by the original Lebowitz inequality. If \(\vartheta=0\), then \(Y=R_{12}=\delta=d=0\) almost surely, hence \(Q=0\); if \(V_i=0\), its source is treated as a zero variable. No GHS assertion is made inside a mixed-field conditional state.

The five-spin chain example also passes direct reconstruction: at internal and external edge correlations \(1/2\), the actual \(+,-\) endpoint event has probability \(15/64\), while \(m_a=2/5\), \(m_b=0\), and \(d=1/10\). It refutes the pointwise loss strengthening. The independent-edge examples correctly calibrate equality and asymptotic sharpness in the broader graph class.

For fixed finite \(D,B\) and fixed sources, the conditional functions depend on finitely many spins through a fixed finite kernel. Local free-volume convergence therefore passes this general theorem to the target state. No growing conditioning sigma algebra is passed through that argument.

## Product observation corollary

The same bound has a direct additional finite-model application to an actual record \(\mathcal Y\) whose conditional likelihood factors over sites, \(\prod_i L_i(\mathcal Y_i\mid\sigma_i)\). Keep nonnegative linear sources in the original zero-field ferromagnet, and replace conditioning on \(\sigma_B\) above by conditioning on \(\mathcal Y\). For positive likelihoods, the posterior changes only site fields, with \(h_i=\frac12\log[L_i(\mathcal Y_i\mid+1)/L_i(\mathcal Y_i\mid-1)]\). FKG and DSS on the original graph give \(0\le c(\mathcal Y)\le C\).

Set \(c_0=C\), \(d=C-c(\mathcal Y)\). Total covariance now gives exactly \(\delta=Ed=R_{12}\), so the centered decomposition and every subsequent conditional-Jensen and tail step above apply unchanged. The same displayed bound for \(Q/(V_1V_2)\), including its zero case, follows. A zero likelihood for one sign pins that spin and is handled by an infinite-field limit; outputs with zero Bayes normalizer have probability zero. Independent Gaussian site records and independent erasure records satisfy these hypotheses.

For fixed finite sources and finitely many such site records, free exhaustion passes the corollary to the actual infinite-volume free state. Indeed, the joint source and recorded-spin vector has a finite state space, so its prior probabilities converge in total variation; applying the fixed channel preserves that convergence. Squared-loss minimization with uniformly bounded predictors then passes each explained second moment. This exhaustion argument supplies no uniform convergence rate as the source support or observation strength grows.

The product hypothesis cannot be dropped after arbitrary processing of the record. For two independent fair spins, observing only \(\mathcal Y=\sigma_1\sigma_2\) gives \(m_1=m_2=0\) but \(Q=1\), with \(V_1=V_2=1\) and \(C=0\). This observation has no sitewise product likelihood.

This is a proved corollary of the audited method, rather than a claim of literature novelty. It supplies an even-response upper bound when odd explained variances are small, with no microscopic saturation conclusion.

## Uniform half-space kernel

Let \(\mu\) be the prescribed critical nearest-neighbor free state on \(\mathbb Z^3\), \(B=\{x_1=0\}\), \(H_+=\{x_1\ge1\}\), and \(\theta(x_1,x')=(-x_1,x')\). ADS supplies \(m^+(\beta_c)=0\), without a quantitative rate. Put \(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\), \(D_N=\Lambda_N\cap H_+\).

Fix a bounded real cylinder \(F\) with finite support \(S\subset H_+\). For a complete plane configuration \(\tau\), let \(p_N^F(\tau)\) be its expectation in \(D_N\) with that plane pinned and all remaining faces free. The plane produces a finite, possibly mixed-sign field \(g(\tau)\). Pinning all remaining exterior neighbors to \(+\) produces \(h_N\ge0\). Every other such boundary choice contributes a field between \(-h_N\) and \(h_N\).

DSS Theorem 1.1 applies pointwise to each \(g(\tau)\) and this same nonnegative \(h_N\):
\[
m_x(g+h_N)-m_x(g-h_N)
\le m_x(h_N)-m_x(-h_N)=2m_x(h_N).
\]
Here \(m_x(h_N)\) is the half-box magnetization with its plane interaction removed. To compare it with the full plus box, add the missing plane and negative-half vertices, then turn on their nonnegative couplings and full-box exterior-plus fields. On every old half-box vertex, \(h_N\) is exactly the retained full-box exterior field. Positive-field GKS therefore gives
\[
m_x(h_N)\le a_N(x):=E_{\Lambda_N}^{+}\sigma_x
\longrightarrow m^+(\beta_c)=0
\quad\text{for each fixed }x.
\]
This comparison is valid even where the plane and outer-field supports overlap.

A common monotone heat-bath coupling keeps any two intermediate boundary choices between the same lower and upper configurations. The extreme configurations disagree at \(x\) with probability half their magnetization difference, at most \(a_N(x)\). A union bound over \(S\) consequently yields
\[
\left|E_{D_N}^{\tau,\eta}F-E_{D_N}^{\tau,\eta'}F\right|
\le\epsilon_N(F):=2\|F\|_\infty\sum_{x\in S}a_N(x)\longrightarrow0.
\]
The bound holds for every plane configuration and does not require \(F\) to be increasing. Using one common coupling avoids an extra factor from comparing separate couplings.

Condition the measure defining \(p_N^F\) outside \(D_k\). The residual outer field at \(D_k\) lies in the same permitted interval, with its plane configuration unchanged. Thus
\[
\sup_\tau|p_N^F(\tau)-p_k^F(\tau)|\le\epsilon_k(F)
\qquad(N\ge k).
\]
The cylinder kernels have a uniform limit \(p_\infty^F\). The same estimate compares every half-space Gibbs boundary limit with it, giving uniqueness for each fixed plane configuration. This controls remote boundary influence for a fixed local observable; it supplies no growing-support rate.

Finite DLR in the actual infinite-volume state gives
\[
\left|E_\mu[F\mid\sigma_{D_k^c}]-p_k^F(\sigma_B)\right|
\le\epsilon_k(F)\quad\mu\text{-almost surely}.
\]
Since \(\sigma_B\subset\sigma_{D_k^c}\), the tower property and uniform convergence identify \(E_\mu[F\mid\sigma_B]=p_\infty^F(\sigma_B)\). If \(H\) is any bounded function of all spins in \(H_+^c\), it is measurable outside every \(D_k\); multiplication and integration give
\[
E_\mu[FH]=E_\mu[p_\infty^F(\sigma_B)H].
\]
Therefore \(E_\mu[F\mid\sigma_{H_+^c}]=p_\infty^F(\sigma_B)\). This establishes conditional independence of the strict halves given the actual whole plane before using it; finite DLR alone was not substituted for this step.

## Reflection and scale consequence

Reflection invariance fixes each plane spin, so \(E[\theta G\mid\sigma_B]=E[G\mid\sigma_B]\) for any bounded local \(G\) in \(H_+\). The preceding identity gives
\[
E[F\,\theta G]
=E\!\left[E(F\mid\sigma_B)E(G\mid\sigma_B)\right].
\]
In a finite symmetric free graph this factorization is immediate, with boundary weight proportional to \(\psi_B Z_D^2\). The infinite statement above identifies its right side with the actual full-plane projection.

For the nonnegative finite linear sources,
\[
r_i=E[M_i\theta M_i],\quad R_{12}=E[M_1\theta M_2],\quad
Q=E[M_1M_2\theta M_1\theta M_2]-C^2.
\]
Lebowitz in the original state cancels the within-half pairing \(C^2\); its remaining pairings and conditional Cauchy–Schwarz give
\[
\boxed{Q\le r_1r_2+R_{12}^2\le2r_1r_2,\qquad
Q/(V_1V_2)\le2\alpha_1\alpha_2.}
\]
Every support is fixed while taking the free-volume limit. The identity can then be applied separately to any large finite support.

For fixed nonzero nonnegative shapes \(f_i\in C_c^\infty(\mathbb R^3)\), use \(M_i=\sum_x f_i((x-a_i)/\ell)\sigma_x\), integer block scale \(\ell\), and integer centers at depth at least \(R\ge C_f\ell\). Write \(G(z)=E\sigma_0\sigma_z\), \(\chi_\ell=\sum_{\|z\|_\infty\le\ell}G(z)\), and \(\Gamma_\ell^2=E(\sum_{x\in\{0,\ldots,\ell-1\}^3}\sigma_x)^2\). The peer's inherited covariance bound gives \(r_i/\Gamma_\ell^2\le C_f\ell/R\). Its proof uses MMS and the sliding-scale infrared bound to obtain \(G(z)\le C\chi_\ell/(\ell^2\|z\|_\infty)\) beyond distance \(6\ell\), with \(\Gamma_\ell^2\asymp\ell^3\chi_\ell\). The reflected block has fixed reflected shape and relative displacement of size at least \(2R/\ell\).

A positive core of each shape contains a cube of side comparable to \(\ell\). Positivity and a fixed finite tiling give \(V_i\ge c_f\Gamma_\ell^2\) at every sufficiently large integer \(\ell\). Hence
\[
\frac{r_i}{V_i}\le C_f\frac{\ell}{R},\qquad
\frac{Q}{V_1V_2}\le C_f\left(\frac{\ell}{R}\right)^2.
\]
This needs no exponent, selected critical scale, or rate for the uniform-kernel limit. The small-scale threshold only ensures that the positive smooth core is sampled.

## Relation to the existing route

The general \(\vartheta\log(1/\vartheta)\) bound newly removes a separate even-response assumption whenever the geometric mean of the two odd explained-variance ratios tends to zero. It applies to an arbitrary finite cut boundary, including a surrounding box boundary. The quadratic bound and exact reflected formula require the actual reflection geometry; they do not control projection onto a surrounding boundary carrying different information.

Our [boundary-information comparison](boundary-information.md#the-additional-saturation-gap) and [sensitivity reduction](boundary-saturation.md) used finite symmetric boxes with safe diagonal exhaustion. The peer now supplies the literal infinite-plane conditional-kernel interpretation. Existing [plane positivity](plane-os-adoption-review.md#finite-positive-form) already followed by free exhaustion without this stronger identification.

For centered products \(A=M_1M_2-E M_1M_2\) and \(B'=N_1N_2-E N_1N_2\) on opposite sides, with all four sources nonnegative linear sums, put \(W_A^\theta=r_1r_2+R_{12}^2\), define \(W_B^\theta\) similarly, and let \(W_{AB}=E[M_1N_1]E[M_2N_2]+E[M_1N_2]E[M_2N_1]\). The form \(K(F,G)=E[F\theta G]\) is a Gram form. Its symmetric tensor square, with vectors \((v_i\otimes v_j+v_j\otimes v_i)/\sqrt2\), proves
\[
W_{AB}^2\le W_A^\theta W_B^\theta.
\]
Thus the upper bound \(E[AB']\le\sqrt{Q_AQ_B}\le\sqrt{W_A^\theta W_B^\theta}\) has its final denominator comparison in the wrong direction for a strict multiplicative gain over \(W_{AB}\). When the denominators are positive, genuine reflected deficits must also overcome this Gram ratio. Zero denominators need no division.

No new estimate supplies uniform recovery of microscopic plane conditional means from continuum-strength noisy records, the missing free-half-space sensitivity bound, or the averaged block gap–energy bound. The [endpoint Schur estimate](endpoint-schur-corrector.md) remains a separate static result with an uncontrolled scale derivative. The signed physical tensor norm and mixed response in the plane certificate likewise remain open; the nonnegative-source Lebowitz bound supplies neither. The general-domain quadratic candidates remain unproved, and the finite examples do not decide them.

## Source and verification

* [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): Theorem 1.1, equation (1.3), allows arbitrary signed \(g\) and nonnegative \(h\); Corollary 1.3, equation (1.4), compares to zero field on the induced free graph after pinned vertices are removed. Both were opened and checked. Neither asserts monotonicity along a mixed-sign field ray.
* [ADS, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3): Corollaries 1.4–1.5 and the nearest-neighbor example in §1.4 give the required three-dimensional critical magnetization conclusion. They were opened and checked; no exponent is imported.
* [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): Theorem 5.6, equation (5.24), explicitly covers nearest-neighbor models in \(d>2\), including \(\beta=\beta_c\); its statement and critical extension were opened and checked. The all-scale application uses the peer's reconstructed MMS and tiling argument, not the paper's four-dimensional Gaussianity theorem.

The root and native-geometry threads reconstructed the complete new main proof; a separate child independently audited the entire infinite-half-space passage and its primary inputs. The root and child then read this complete adoption review, including the product-observation corollary, its infinite-state extension, and its scope counterexample; both passed. No numerical checker was replayed, and no peer file was edited. This review is complete and frozen.
