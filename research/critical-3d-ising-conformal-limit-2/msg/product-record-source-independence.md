# Source independence from a complete product record

Date: 2026-10-07. This note proves that a complete independent site-observation record which predicts a positive linear source poorly also predicts every Lipschitz function of that source poorly. For a fixed finite source vector with uniformly controlled tails, vanishing positive-envelope prediction implies convergence of its conditional law to its prior law in every integrated finite-order Wasserstein distance. It also makes the output law insensitive, in chi-squared divergence, to bounded source tilts with the observation channel unchanged.

The finite mechanism is association of the actual likelihood-field record. It extends the inherited [boundary envelope argument](../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md) and the [product-record odd-to-even comparison](even-response-adoption-review.md). The Gaussian plane application extends [boundary-information](boundary-information.md), whose \(\mathcal I\) denotes explained variance, not Shannon mutual information.

Status: complete proof; all equations and limiting passages passed an [independent review](product-record-source-independence-review.md).

## Finite product-record comparison

Let \(\sigma\in\{-1,1\}^{\Lambda}\) have any finite Ising law with nonnegative pair couplings and arbitrary site fields. Given \(\sigma\), observe independent site records

\[
\mathbb P(dy\mid\sigma)=\prod_{i\in\Lambda}Q_i^{\sigma_i}(dy_i).
\tag{1}
\]

Each output space is standard Borel. An unobserved site has the same channel law for both signs. Gaussian site records, independent erasures, and exact site reveals are examples. The record \(Y=(Y_i)_{i\in\Lambda}\) is the complete record in (1).

Let \(M=\sum_i w_i\sigma_i\), with \(w_i\ge0\). For any real observable \(F\) such that both \(M+F\) and \(M-F\) are increasing in the spin coordinates,

\[
\boxed{\quad
\operatorname{Var}\mathbb E[F\mid Y]
\le \operatorname{Var}\mathbb E[M\mid Y].
\quad}
\tag{2}
\]

Here and below a constant in \(M\) would not affect the conclusion.

To prove this, dominate \(Q_i^+\) and \(Q_i^-\) by the finite measure \(\nu_i=Q_i^++Q_i^-\), write their densities as \(l_i^\pm\), and set

\[
h_i(y_i)=\frac12\log\frac{l_i^+(y_i)}{l_i^-(y_i)}
\in[-\infty,\infty].
\tag{3}
\]

The simultaneous zero set has \(\nu_i\)-measure zero. A value \(+\infty\) or \(-\infty\) pins the corresponding spin. Bayes' formula says that the conditional spin law given the complete \(Y\) depends only on \(h=(h_i)\): it has the original nonnegative pair couplings and its original fields plus \(h_i\). Thus replacing \(Y\) by \(h\) in a conditional expectation loses no information about any spin observable.

The conditional law of \(h_i\) given \(\sigma_i=+1\) stochastically dominates its law given \(\sigma_i=-1\). For an endpoint-safe proof, \(l_i^+-l_i^-=\tanh h_i\), including at infinite \(h_i\), and \(\mathbb E_{\nu_i/2}\tanh h_i=0\). For every bounded increasing \(q\),

\[
\mathbb E[q(h_i)\mid\sigma_i=+1]
-\mathbb E[q(h_i)\mid\sigma_i=-1]
=2\operatorname{Cov}_{\nu_i/2}(q(h_i),\tanh h_i)\ge0.
\tag{4}
\]

The last inequality is the elementary nonnegative covariance of two increasing functions of one ordered random variable. A monotone quantile coupling therefore constructs each \(h_i\) as an increasing function of \(\sigma_i\) and an independent uniform variable. The prior spin vector is associated by FKG, adjoining independent uniform variables preserves association, and increasing images preserve association. Consequently the actual joint law of \(h\) is associated. Its coordinates need not be independent.

For any increasing spin observable \(A\), its Gibbs expectation is increasing in every finite added field by FKG. The same statement at infinite fields follows by limits and allows pins. Apply this to \(A=M+F\) and \(A=M-F\). With \(m_A(h)=\mathbb E[A\mid h]\), association of \(h\) gives

\[
0\le\operatorname{Cov}(m_M+m_F,m_M-m_F)
=\operatorname{Var}(m_M)-\operatorname{Var}(m_F),
\tag{5}
\]

which proves (2). The argument uses neither a Gaussian channel nor a signed-field covariance comparison.

The complete-product-record condition matters. For two independent fair spins, the processed record \(Y=\sigma_1\sigma_2\) predicts neither individual spin but determines their product. It is not itself a sitewise product record. Once (2) has been established using a small prediction bound for a complete product record, every further processing inherits the resulting upper bounds by conditional-expectation contraction. One cannot replace the right side of (2) by the odd prediction from an arbitrary processed record.

## Normalized source and vector envelope

For the remaining quantitative claims, first assume that the prior has zero field. Let

\[
M_j=\sum_i w_{j,i}\sigma_i,\qquad
w_{j,i}\ge0,\qquad
V_j=\mathbb E M_j^2>0,\qquad
X_j=M_j/\sqrt{V_j},
\]
\[
\alpha_j=\operatorname{Var}\mathbb E[X_j\mid Y],\qquad
\varepsilon=\left(\sum_{j=1}^k\sqrt{\alpha_j}\right)^2.
\tag{6}
\]

Zero sources are omitted. For a fixed \(k\), every \(X_j\) is centered, has variance one, and obeys

\[
\mathbb E e^{tX_j}\le e^{t^2/2},\qquad
\mathbb P(|X_j|>u)\le2e^{-u^2/2}.
\tag{7}
\]

Indeed, if \(L(t)=\log\mathbb E e^{tM_j}\), GHS gives \(L'''(t)\le0\) for \(t\ge0\). Hence \(L''(t)\le L''(0)=V_j\), and \(L(0)=L'(0)=0\). Integrating twice and using spin-flip symmetry proves (7). This variance proxy is asserted for the zero-field nonnegative sources in (6), not for arbitrary-field priors.

Suppose \(\varphi:\mathbb R^k\to\mathbb R\) is coordinatewise Lipschitz with constants \(L_j\ge0\), meaning

\[
|\varphi(x)-\varphi(x')|
\le\sum_{j=1}^kL_j|x_j-x_j'|.
\]

A spin increase increases every \(X_j\), so the observable \(M_\varphi=\sum_jL_jX_j\) satisfies \(M_\varphi\pm\varphi(X)\) increasing. Applying (2), then the triangle inequality in centered \(L^2\), yields

\[
\boxed{\quad
\sqrt{\operatorname{Var}\mathbb E[\varphi(X)\mid Y]}
\le\sum_{j=1}^kL_j\sqrt{\alpha_j}.
\quad}
\tag{8}
\]

For one source this is \(\operatorname{Var}\mathbb E[\varphi(X)\mid Y]\le\operatorname{Lip}(\varphi)^2\alpha\). Formula (8), including its coefficients, is the multivariate envelope bound used below. If every \(\alpha_j=0\), bounded Lipschitz functions already show that the whole source vector \(X\) is independent of the complete record \(Y\).

## Polynomial prediction

Let \(P(x)=\sum_\nu p_\nu x^\nu\) be a fixed polynomial of degree \(d\ge1\). Define

\[
A_j(P)=\sum_\nu |p_\nu|\nu_j,\qquad
A(P)=\sum_\nu|p_\nu|,
\qquad
T_Kx=(\max(-K,\min(x_j,K)))_{j=1}^k.
\tag{9}
\]

For \(K\ge1\), \(P_K=P\circ T_K\) has coordinate Lipschitz constants at most \(A_j(P)K^{d-1}\). Consequently

\[
\sqrt{\operatorname{Var}\mathbb E[P_K(X)\mid Y]}
\le K^{d-1}\sum_jA_j(P)\sqrt{\alpha_j}.
\tag{10}
\]

Put \(R=\max_j|X_j|\). The elementary bound

\[
|P(X)-P_K(X)|
\le2A(P)(1+R)^d\mathbf1_{\{R>K\}}
\]

and (7) give

\[
\|P(X)-P_K(X)\|_2
\le C_{P,k}e^{-K^2/8}.
\tag{11}
\]

For example, apply Cauchy–Schwarz to the squared bound and use \(\mathbb P(R>K)\le2ke^{-K^2/2}\); the remaining \(4d\)-moment is uniformly bounded. The operator \(F\mapsto\mathbb E[F\mid Y]-\mathbb EF\) is a contraction on \(L^2\), so (10)–(11) imply

\[
\sqrt{\operatorname{Var}\mathbb E[P(X)\mid Y]}
\le K^{d-1}\sum_jA_j(P)\sqrt{\alpha_j}
+C_{P,k}e^{-K^2/8}.
\tag{12}
\]

Choosing \(K=\sqrt{8\log(1/\varepsilon)}\) when \(0<\varepsilon\le e^{-1}\), and using the uniform second-moment bound otherwise, proves

\[
\boxed{\quad
\operatorname{Var}\mathbb E[P(X)\mid Y]
\le C_{P,k}\,\omega_d(\varepsilon),\qquad
\omega_d(u)=
\begin{cases}
0,&u=0,\\
u[\log(e/u)]^{d-1},&0<u\le1,\\
1,&u>1.
\end{cases}
\quad}
\tag{13}
\]

For \(u=0\), the conclusion follows directly by sending \(K\to\infty\) in (12). A constant polynomial has zero prediction variance. For any sequence with fixed \(k,P\) and \(\varepsilon\to0\), the centered conditional expectation of \(P(X)\) also tends to zero in every finite \(L^q\): use (13), conditional Jensen, the uniform moments from (7), and interpolation. This controls every fixed higher polynomial observable without a separate even-response premise.

## Conditional source law

Let \(\mu=\mathcal L(X)\), and let \(\mu_Y=\mathcal L(X\mid Y)\) be a regular conditional law. Write \(W_r\) for Wasserstein distance on \(\mathbb R^k\) with Euclidean cost of order \(1\le r<\infty\). For any sequence of the finite experiments above, with fixed \(k\),

\[
\boxed{\qquad
\varepsilon_n\longrightarrow0
\quad\Longrightarrow\quad
\mathbb E W_r(\mu_{Y_n,n},\mu_n)^r\longrightarrow0
\quad\text{for every }1\le r<\infty.
\qquad}
\tag{14}
\]

There is no assumption that the changing marginal laws \(\mu_n\) converge.

Here is a finite compact-net bound proving (14). For \(R\ge1\), let \(\mathcal F_R\) be the functions on \([-R,R]^k\) with Euclidean Lipschitz constant at most one and value zero at the origin. For \(\eta>0\), choose a finite \(\eta\)-net in the uniform norm, with members in \(\mathcal F_R\), and let its cardinality be \(N=N(k,R,\eta)\). Such a net exists by compactness. Each member composed with \(T_R\) has all coordinate Lipschitz constants at most one. Formula (8), followed by the bound of a maximum by an \(\ell^2\) norm, gives

\[
\mathbb E W_1((T_R)_\#\mu_Y,(T_R)_\#\mu)
\le 2\eta+\sqrt{N\varepsilon}.
\tag{15}
\]

Indeed the Wasserstein dual supremum is over \(\mathcal F_R\); replacing a function by a net member changes its difference of expectations by at most \(2\eta\). Each net member has centered conditional expectation with squared \(L^2\) norm at most \(\varepsilon\).

On this cube, \(W_r^r\le(2R\sqrt{k})^{r-1}W_1\). Couple a vector with its clipped version to control both unclipped tails, and use the Wasserstein triangle inequality followed by \((a+b+c)^r\le3^{r-1}(a^r+b^r+c^r)\). Since

\[
\mathbb E|X-T_RX|^r
\le\mathbb E\bigl[|X|^r\mathbf1_{\{\max_j|X_j|>R\}}\bigr]
\le C_{k,r}e^{-R^2/4},
\]

where the last step is Cauchy–Schwarz and (7), one obtains

\[
\mathbb E W_r(\mu_Y,\mu)^r
\le3^{r-1}\left[
2C_{k,r}e^{-R^2/4}
+(2R\sqrt{k})^{r-1}
\bigl(2\eta+\sqrt{N(k,R,\eta)\varepsilon}\bigr)
\right].
\tag{16}
\]

The posterior tail contribution has the same expectation as the prior tail contribution by the tower property. Thus (16) is an integrated estimate, not merely convergence in probability or convergence of a capped distance. First fix \(R,\eta\) and send \(\varepsilon_n\to0\); then send \(\eta\to0\) and \(R\to\infty\). This proves (14). If \(\varepsilon=0\), the same argument proves \(\mu_Y=\mu\) almost surely.

The conclusion concerns the law of the fixed finite source vector. It does not assert vanishing Shannon mutual information, joint total-variation distance, or independence of the entire microscopic spin configuration.

## Unchanged-channel source tilt

For one normalized source \(X\) as in (6), put \(\alpha=\operatorname{Var}\mathbb E[X\mid Y]\in[0,1]\). Tilt the spin prior by \(e^{tX}\), and retain exactly the same channel (1). Let \(\mathbb P_Y^t\) and \(\mathbb P_Y\) denote the tilted and original output laws. Bayes' formula gives the exact identity

\[
\frac{d\mathbb P_Y^t}{d\mathbb P_Y}
=\frac{\mathbb E[e^{tX}\mid Y]}{\mathbb E e^{tX}},
\qquad
\chi^2(\mathbb P_Y^t\Vert\mathbb P_Y)
=\frac{\operatorname{Var}\mathbb E[e^{tX}\mid Y]}
{(\mathbb E e^{tX})^2}.
\tag{17}
\]

For \(|t|\le T\), \(x\mapsto e^{tT_Kx}\) has Lipschitz constant at most \(Te^{TK}\). Also

\[
\|e^{tX}-e^{tT_KX}\|_2
\le2\sqrt2\,e^{2T^2-K^2/8}.
\tag{18}
\]

To verify the constant, bound the pointwise difference by \(2e^{T|X|}\mathbf1_{\{|X|>K\}}\), use Cauchy–Schwarz, \(\mathbb E e^{4T|X|}\le2e^{8T^2}\), and (7). The centered conditional-expectation contraction and (8) now yield

\[
\sqrt{\operatorname{Var}\mathbb E[e^{tX}\mid Y]}
\le Te^{TK}\sqrt\alpha+2\sqrt2\,e^{2T^2-K^2/8}.
\tag{19}
\]

Jensen gives \(\mathbb E e^{tX}\ge1\). For \(0<\alpha\le1\), take \(K=2\sqrt{\log(1/\alpha)}\) in (19). This choice, including \(K=0\) at \(\alpha=1\), is allowed in this Lipschitz estimate. Consequently

\[
\boxed{\quad
\sup_{|t|\le T}\chi^2(\mathbb P_Y^t\Vert\mathbb P_Y)
\le
\alpha\left[
T e^{2T\sqrt{\log(1/\alpha)}}
+2\sqrt2\,e^{2T^2}
\right]^2.
\quad}
\tag{20}
\]

In particular this is \(O_{T,\zeta}(\alpha^{1-\zeta})\) for every fixed \(0<\zeta<1\). At \(\alpha=0\), use (19) with \(K\to\infty\): the divergence is exactly zero for every finite \(t\), and the right side of (20) is defined as its zero limit. The assertion compares actual output laws and requires no limiting source distribution.

A vector version is useful. For \(X\) as in (6), \(\|t\|_1\le T\), and \(0<\varepsilon\le1\), apply (8) to \(e^{t\cdot T_Kx}\). Its coordinate constants are \(|t_j|e^{TK}\), so its prediction norm is at most \(Te^{TK}\sqrt\varepsilon\). The tail bound in (18) becomes

\[
\|e^{t\cdot X}-e^{t\cdot T_KX}\|_2
\le2\sqrt{2k}\,e^{2T^2-K^2/8}.
\tag{21}
\]

For this step, \(|t\cdot X|\le\sum_j|t_j||X_j|\), and convexity gives
\(\mathbb E e^{4\sum_j|t_j||X_j|}\le2e^{8T^2}\); combine it with \(\mathbb P(\max_j|X_j|>K)\le2ke^{-K^2/2}\). Thus (20) holds with \(\alpha\) replaced by \(\varepsilon\) and \(2\sqrt2\) by \(2\sqrt{2k}\), uniformly for \(\|t\|_1\le T\), for the prior tilt \(e^{t\cdot X}\). At \(\varepsilon=0\) the output laws agree exactly. For \(\varepsilon>1\), conditional Jensen and the same exponential bound give the harmless uniform estimate \(\chi^2\le2e^{2T^2}\).

## General positive envelope

The normalization in (6) is convenient, not necessary. Let \(U_j=\sum_i b_{j,i}\sigma_i\), with possibly signed coefficients, and suppose one positive source

\[
M=\sum_i w_i\sigma_i,\qquad
w_i\ge\sum_{j=1}^k|b_{j,i}|,
\qquad
\mathbb E M^2\le C,\qquad
\rho=\operatorname{Var}\mathbb E[M\mid Y]
\tag{22}
\]

is available. If \(\varphi\) has all coordinate Lipschitz constants at most \(L\), then \(LM\pm\varphi(U)\) are increasing. Therefore

\[
\operatorname{Var}\mathbb E[\varphi(U)\mid Y]\le L^2\rho.
\tag{23}
\]

Each signed \(U_j\) obeys \(\mathbb E e^{tU_j}\le e^{Ct^2/2}\). To see this, spin-flip symmetry removes odd moments, and the nonnegativity of every even spin product expectation bounds each even moment of \(U_j\) by that of its absolute-coefficient source, then by that of \(M\). Apply (7) before normalization to \(M\). No lower bound on any source variance is needed.

For fixed \(k,C\), proofs (9)–(21) now apply after rescaling the tail parameter. In particular \(\rho_n\to0\) implies the integrated convergence in (14) for \(U_n\), prediction convergence for every fixed polynomial, and

\[
\sup_{\|t\|_1\le T}
\chi^2(\mathbb P_{Y_n}^{\,t\cdot U_n}\Vert\mathbb P_{Y_n})
\longrightarrow0
\tag{24}
\]

with the channel unchanged. More quantitatively, for \(0<\rho\le1\), the proof gives \(O_{C,k,T,\zeta}(\rho^{1-\zeta})\) for every \(0<\zeta<1\). For example use the cutoff \(K=2\sqrt{C\log(1/\rho)}\) when \(C>0\); the tail bound is \(2\sqrt{2k}\exp(2CT^2-K^2/(8C))\), while the Lipschitz prediction term is \(Te^{TK}\sqrt\rho\). When \(C=0\), all the sources vanish almost surely. If \(\rho=0\), the finite source vector is exactly independent of \(Y\), and every tilt in (24) leaves its output law unchanged.

Small prediction of a signed source alone is not a substitute for (22): the positive envelope is part of the hypothesis.

## Gaussian plane consequence

Assume the actual critical free-state covariance upper bound

\[
G(x,y)\le C_0(1+|x-y|)^{-2\Delta},
\qquad \frac12<\Delta<1.
\tag{25}
\]

Fix finitely many compactly supported bulk test functions \(f_j\), all supported a positive distance from the plane, and the corresponding sources

\[
U_{j,a}=c\,a^{3-\Delta}\sum_x f_j(ax)\sigma_x.
\]

Choose a nonnegative compactly supported envelope \(h\ge\sum_j|f_j|\), with its support still separated from the plane, and put \(M_a=c\,a^{3-\Delta}\sum_xh(ax)\sigma_x\), taking the field normalization \(c>0\). The usual cell-sum bound from (25) gives \(\sup_a\mathbb E M_a^2<\infty\).

Observe any finite subset \(I_a\) of the lattice plane through the actual independent Gaussian records \(Y_i=\sqrt{s_i}\sigma_i+Z_i\), with arbitrary \(s_i\ge0\), and define

\[
B_a=\sum_{i,j\in I_a}s_i s_j G(i,j)^2.
\]

The established [finite prediction estimate and plane sum](boundary-information.md), equations (6) and (8)–(10), give

\[
\rho_a=\operatorname{Var}\mathbb E[M_a\mid Y_a]
\le C_h a^{2\Delta-1}\sqrt{B_a}.
\tag{26}
\]

Consequently

\[
B_a=o(a^{2-4\Delta})
\quad\Longrightarrow\quad
\mathbb E W_r\!\left(
\mathcal L((U_{j,a})_{j=1}^k\mid Y_a),
\mathcal L((U_{j,a})_{j=1}^k)
\right)^r\longrightarrow0
\tag{27}
\]

for every finite \(r\ge1\). The higher-polynomial conclusion and the uniform bounded-source-tilt output bound (24) hold as well. In particular every bounded Hilbert–Schmidt budget has these consequences. The result allows changing patch size and arbitrary nonuniform precisions, and requires neither positive limiting source variance nor convergence of the source marginal law. More explicitly, with \(q_a=a^{2\Delta-1}\sqrt{B_a}\to0\), a fixed degree-\(d\ge1\) polynomial has prediction variance at most \(C_P\omega_d(q_a)\), with the zero convention in (13), and the bounded-source-tilt chi-squared divergence is \(O_{T,\zeta}(q_a^{1-\zeta})\).

All finite association and channel arguments pass to the free state by finite-volume exhaustion. For a fixed mesh, finite source support, and finite record set, the spin marginal converges in total variation; applying the fixed channel preserves total-variation convergence, and bounded-observable prediction variance converges, for example by its bounded squared-loss variational formula. Apply this to the clipped observables used above and then the uniform tail estimates. The plane estimate (26) is already uniform in the outer free box. Thus (27) concerns the actual free-state record. A countable plane record is also covered if its finite restrictions have a common finite budget bound: conditional expectations converge in \(L^2\) along the increasing finite-record sigma-fields before the source-law argument is applied.

The prior note's \(\mathcal I\) is not Shannon mutual information. The distinct [microscopic Shannon-information bound](microscopic-channel-information.md), equation (3), sums over every spin in the source support, so its conditional Pinsker consequence does not follow merely from the plane budget in (27) for a macroscopic smear. The new input here is the full-product-record comparison (2). This consequence still proves neither microscopic boundary saturation nor a strict four-point deficit, and supplies no conformal covariance or uniqueness of a scaling limit.
