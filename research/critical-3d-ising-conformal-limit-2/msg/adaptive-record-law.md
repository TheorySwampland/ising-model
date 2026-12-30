# Source-law stability under adaptive spin queries

Date: 2026-10-07. Legal adaptive single-spin queries satisfy the positive-envelope prediction comparison even though their complete transcript need not be a product channel. Consequently the [conditional-law modulus](product-record-stability.md) applies to their full finite-source posterior laws. With actual block-variance normalization, \(o(R)\) queries reveal asymptotically no such source law, without a power-law or field-limit premise. On a sequence of actual critical scales, those query posteriors remain separated from the posterior given the full microscopic plane.

The scalar query budget and record-scale construction are taken from the fully read [peer proof](https://github.com/TheorySwampland/ising-model/blob/80362ff71d0c2ad8f77d6067fa68ac17e903bca5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-response.md) and [peer review](https://github.com/TheorySwampland/ising-model/blob/80362ff71d0c2ad8f77d6067fa68ac17e903bca5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-boundary-response.md), pinned at \(\texttt{80362ff71d0c2ad8f77d6067fa68ac17e903bca5}\). The addition here is the adaptive positive-envelope contraction and its integrated posterior-law consequence.

Status: complete proof; all equations and limit passages passed an [independent review](adaptive-record-law-review.md).

## Legal query experiment

Let \(\sigma\) have a finite ferromagnetic pair-Ising law on \(V\), initially allowing arbitrary site fields. Retain a complete native baseline \(Y=(Y_i)_{i\in V}\): conditional on the spins, the site outputs are independent, and the channel at site \(i\) depends only on \(\sigma_i\). Output spaces are standard Borel; exact pins and unobserved sites are allowed. Let \(S\) be an auxiliary random seed independent of \((\sigma,Y)\), and put

\[
\mathcal F_0=\sigma(Y,S).
\]

At step \(j\), the queried site \(I_j\) is measurable with respect to the retained baseline, seed, and preceding query history. The only new spin information is \(\sigma_{I_j}\). Retain the index and answer:

\[
\mathcal F_j=\mathcal F_{j-1}\vee\sigma(I_j,\sigma_{I_j}).
\tag{1}
\]

A stopping decision must use the same available information. There is a deterministic cap \(n\); stopped steps, repeated queries, and already pinned sites contribute zero increments. The policy must not use any unrecorded spin information.

Conditional on the baseline and a legal history, the remaining spin law is the baseline ferromagnet with exactly the queried spins pinned. Indeed, once the retained seed and previous answers are fixed, every decision is determined. It imposes no further relative weighting on compatible unqueried configurations. The actual signed likelihood fields are retained. This conditional statement replaces any claim that the whole adaptive transcript has a product likelihood.

## One-query contraction

Let \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\), and suppose \(M+F\) and \(M-F\) are increasing spin observables. At a nondegenerate step, define the conditional binary regression slope

\[
d_j(F)=\frac12\left(
\mathbb E[F\mid\mathcal F_{j-1},\sigma_{I_j}=+1]
-\mathbb E[F\mid\mathcal F_{j-1},\sigma_{I_j}=-1]\right).
\]

FKG in the current pinned ferromagnet implies
\(d_j(M)\pm d_j(F)\ge0\). Hence \(|d_j(F)|\le d_j(M)\). With \(m_j(F)=\mathbb E[F\mid\mathcal F_j]\), binary regression gives exactly

\[
m_j(F)-m_{j-1}(F)
=d_j(F)\left(\sigma_{I_j}
-\mathbb E[\sigma_{I_j}\mid\mathcal F_{j-1}]\right).
\tag{2}
\]

At a zero-variance or stopped step set both slopes to zero. Conditional variances in (2) therefore compare using the same nonnegative factor \(\operatorname{Var}(\sigma_{I_j}\mid\mathcal F_{j-1})\). Orthogonality of the Doob increments proves

\[
\boxed{\quad
\mathbb E|m_n(F)-m_0(F)|^2
\le \mathbb E|m_n(M)-m_0(M)|^2
=:\rho_M.
\quad}
\tag{3}
\]

The policy and retained history are the same on both sides. The comparison also holds conditionally on the initial baseline and seed.

For a zero-field original prior, let \(G_0\) be its free two-point function and put \(A(z)=\sum_xw_xG_0(x,z)\). DSS pin influence in the remaining graph, followed by zero-field domain comparison, gives \(d_j(M)\le A(I_j)\). Already pinned source terms are constants and may be omitted. Thus

\[
\rho_M\le
\mathbb E\sum_{\text{queried steps }j}A(I_j)^2
\le nA_*^2
\tag{4}
\]

whenever all eligible sites have \(A(z)\le A_*\). The same bound remains valid with any larger deterministic zero-field comparison kernel. This is the peer's sequential query estimate, with the retained native baseline allowed: its likelihood only adds the signed fields permitted by DSS.

## Finite source law

Take a fixed vector \(U=(U_1,\ldots,U_k)\), with \(U_\ell=\sum_x b_{\ell,x}\sigma_x\), and choose

\[
w_x\ge\sum_{\ell=1}^k|b_{\ell,x}|,\qquad
\mathbb E_0 M^2\le C.
\tag{5}
\]

The quantitative law conclusion uses a zero-field original prior. Its signed source marginals have the common unconditional sub-Gaussian proxy \(C\), by positive-envelope moment comparison. No conditional GHS estimate is asserted after observing the baseline.

For a function \(\varphi\) whose coordinate Lipschitz constants are at most \(L\), the observables \(LM\pm\varphi(U)\) are increasing. Applying (3) yields

\[
\mathbb E|m_n(\varphi(U))-m_0(\varphi(U))|^2
\le L^2\rho_M.
\tag{6}
\]

Let \(\nu_j=\mathcal L(U\mid\mathcal F_j)\). The compact-net proof in [product-record-stability](product-record-stability.md), equations (8)–(11), requires only (6) and common unconditional tails; it does not require that \(\mathcal F_n\) itself be a product record. It gives, for every fixed \(1\le r<\infty\),

\[
\boxed{\qquad
\mathbb E W_r(\nu_n,\nu_0)^r
\le\Omega_{k,r,C}(\rho_M)
\le\Omega_{k,r,C}(nA_*^2),
\qquad \Omega_{k,r,C}(u)\longrightarrow0\quad(u\downarrow0).
\qquad}
\tag{7}
\]

Here \(W_r\) uses Euclidean cost on \(\mathbb R^k\). Explicitly, for a coordinate cutoff \(K\ge1\) and a finite \(\eta\)-net of anchored one-Lipschitz functions on the cube, the bound is

\[
3^{r-1}\left[
2C_{k,r,C}e^{-K^2/(4C)}
+(2K\sqrt{k})^{r-1}
\left(2\eta+\sqrt{N(k,K,\eta)\rho_M}\right)
\right],
\tag{8}
\]

when \(C>0\); taking the infimum defines the same modulus. Both averaged posterior tails equal the corresponding prior tail. If \(C=0\), all sources vanish; if \(\rho_M=0\), the two conditional source laws agree almost surely.

The estimate is annealed over the original experiment, uniformly over allowed baselines and policies. Since the seed is independent, \(\nu_0=\mathcal L(U\mid Y)\). If the baseline is trivial, it is the prior law. No source marginal limit is required. Retaining only part of the final transcript, while keeping the baseline, preserves the upper bound in terms of the full transcript's \(\rho_M\), by conditional-expectation contraction and the same compact-net argument. It does not assert (3) with the smaller transcript's envelope variance.

## Actual block normalization

Use the specified three-dimensional nearest-neighbor critical free state, without a fixed-power hypothesis. For integers \(R\ge1\), set

\[
Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
\chi_R=\sum_{x\in Q_R}G(x),\qquad
\Gamma_R^2=\sum_{x,y\in Q_R}G(x-y).
\tag{9}
\]

In a finite free box \(\Lambda_N\), take fixed bounded compactly supported profiles \(f_1,\ldots,f_k\), supported a positive physical distance from the plane, and

\[
U_{\ell,R,N}=\Gamma_R^{-1}
\sum_{x\in\Lambda_N} f_\ell(x/R)\sigma_x.
\tag{10}
\]

Allow queries on the plane inside the box and any retained complete native baseline in that box. The policies and baseline channels may depend on \(R,N\).

Here are explicit uniform envelope bounds. Choose bounded compact \(h\ge\sum_\ell|f_\ell|\), let \(H=\|h\|_\infty\), and cover the lattice support of \(h(x/R)\) by at most \(K\) translates of \(Q_R\), where \(K\) depends only on the fixed support. Put \(M_{R,N}=\Gamma_R^{-1}\sum_{x\in\Lambda_N}h(x/R)\sigma_x\). Nonnegative covariance, finite-volume domain comparison, translation invariance of \(G\), and the \(L^2\) triangle inequality give

\[
\mathbb E M_{R,N}^2\le H^2K^2.
\tag{11}
\]

Each translated block magnetization has variance at most \(\Gamma_R^2\), including when intersected with the finite box. MMS sliding of a fixed cube gives \(\sup_z\sum_{x\in b+Q_R}G(x-z)\le\chi_R\). Hence every possible query site has

\[
A_*\le HK\,\chi_R/\Gamma_R.
\tag{12}
\]

The peer proof's equations (3.3)–(3.5) establish the elementary bounds

\[
\Gamma_R^2\ge(R+1)^3\chi_R,\qquad
\chi_R\le C_0(R+1)^2,
\]

by overlap counting and the actual critical IR–MMS upper bound. Therefore

\[
n_RA_*^2
\le C_0H^2K^2\,\frac{n_R}{R+1}.
\tag{13}
\]

Combining (7), (11), and (13), any deterministic query cap \(n_R=o(R)\) gives

\[
\boxed{\quad
\sup_{N,\ \mathrm{legal\ policy,\ native\ baseline}}
\mathbb E W_r\!\left(
\mathcal L(U_{R,N}\mid\mathcal F_{n_R}),
\mathcal L(U_{R,N}\mid Y)
\right)^r\longrightarrow0.
\quad}
\tag{14}
\]

The boxes contain the fixed source supports at that scale; the constants are independent of the boxes, queries, and baseline channels. With a trivial baseline, (14) says the adaptive transcript predicts asymptotically no information about the finite source law in this integrated Wasserstein sense. It is not a Shannon-information or total-variation statement.

## Record-scale separation from the full plane

This final consequence uses a trivial baseline, apart from an independent seed. Let

\[
X^\pm_{R,N}=\Gamma_R^{-1}
\sum_{x\in(\pm3Re_1+Q_R)\cap\Lambda_N}\sigma_x,
\qquad
B_N=\Lambda_N\cap\{x_1=0\},
\]

where the free boxes \(\Lambda_N=[-N,N]^3\) are symmetric. The pinned peer proof, §3.2, constructs deterministic \(R_j\to\infty\) such that the infinite-volume reflected block covariance obeys

\[
\frac{\displaystyle\sum_{x\in3R_je_1+Q_{R_j}}
                  \sum_{y\in-3R_je_1+Q_{R_j}}G(x-y)}
     {\Gamma_{R_j}^2}
\ge c_*:=\frac1{53248}.
\tag{15}
\]

For attribution and dependency clarity, the construction takes record maxima of \((n+1)^qG(ne_1)\), with \(q=5/2\), and sets \(R=\lfloor n/16\rfloor\). The actual Simon lower bound makes these records unbounded; MMS and shell counting bound the block variance by the record value and give \(c_*=(3-q)/(26\,16^q)\). This does not rely on a fixed power law, an existing field limit, or the separate ADC regular-scale argument.

Let \(\mathcal H_{j,N}\) be a legal plane-query transcript using at most \(n_j=o(R_j)\) queries and its independent seed. There is no free additional spin record. Put \(M_{j,N}=\mathbb E[X^+_{R_j,N}\mid\sigma_{B_N}]\). Finite-box DLR and reflection give
\(\mathbb E M_{j,N}^2=\mathbb E[X^+_{R_j,N}X^-_{R_j,N}]\).
Although the seed need not be measurable from the plane, its independence gives
\(\mathbb E[M_{j,N}\mid\mathcal H_{j,N}]
=\mathbb E[X^+_{R_j,N}\mid\mathcal H_{j,N}]\).
Thus (13) implies

\[
\mathbb E\left|M_{j,N}
-\mathbb E[X^+_{R_j,N}\mid\mathcal H_{j,N}]\right|^2
\ge
\mathbb E[X^+_{R_j,N}X^-_{R_j,N}]
-C n_j/(R_j+1).
\tag{16}
\]

Wasserstein distance dominates the distance between means. Apply this pointwise to the two actual conditional laws, then take the outer-box limit first:

\[
\boxed{\quad
\liminf_{j\to\infty}\liminf_{N\to\infty}
\mathbb E W_2\!\left(
\mathcal L(X^+_{R_j,N}\mid\sigma_{B_N}),
\mathcal L(X^+_{R_j,N}\mid\mathcal H_{j,N})
\right)^2
\ge c_*>0.
\quad}
\tag{17}
\]

No law limit for the changing transcripts or full-plane conditional means is presumed. The scalar statement also bounds a vector Wasserstein distance if that vector contains this normalized block source as a coordinate. For other arbitrary vectors, no lower bound is asserted.

The result separates a vanishing microscopic query budget from collective plane information. A fixed smooth plane smear aggregates order \(R^2\) spins and is outside the \(o(R)\) query class. Neither (14) nor (17) proves approximation by fixed smooth trace cylinders, microscopic saturation, screening, or a non-Gaussian scaling limit.
