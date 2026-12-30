# Plane projection and finite Gaussian state review

Research date: 2026-10-08. Reviewer: modular-geometry subagent. The unit's `ENTRY.md`, `input/problem.md`, `input/README.md`, and the repository `AGENTS.md` were read in full. Other units were read only. This note independently derives the projection constant and checks the proposed finite-rank mechanism. It does not certify an infinite-volume lattice conditional-independence theorem or a new Ising scaling limit.

## Review result

The proposed constant is correct:

\[
 L_R=(1-\Delta)R^{-2\Delta},\qquad
 \frac{L_R}{(2R)^{-2\Delta}}=2^{2\Delta}(1-\Delta)<1,
 \quad \tfrac12<\Delta<1.
 \tag{1}
\]

Here `point prediction` must mean the limit of predictions of mollified bulk probes, or the norm of a covariance representer on the plane. A three-dimensional field with covariance \(|x-y|^{-2\Delta}\) has no square-integrable point value.

The finite-rank argument also passes after specifying the boundary-state class. At a fixed nonzero tangential momentum, the reflected covariance is a strict Gram kernel of a continuum of exponentials. It has infinite rank, and subtracting the scalar plane-trace predictor still leaves infinite rank. Therefore no finite number of **jointly Gaussian, translation-covariant boundary channels per momentum** can give exact conditional independence. A finite-dimensional jointly Gaussian boundary vector is excluded by an entirely ordinary smeared-observable version below.

The restriction on the state class matters. The conclusion does not exclude a non-Gaussian boundary state, an infinite number of Gaussian channels, or microscopic information disappearing from every fixed macroscopic trace. Conditional independence is not automatically preserved by field convergence and all fixed mixed moments.

## Source distinction

The qualitative positive trace residual is already established in [boundary-information.md, equations (23)–(28)](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-2/msg/boundary-information.md). Its nondegenerate exponential-mixture proof agrees with the calculation below. The same note explicitly retains the missing uniform boundary-sufficiency estimate and does not assume infinite-half-space conditional independence from an arbitrary weak limit.

The stronger Gaussian assertion that the completed boundary germ equals the trace, with a positive residual after conditioning on separated slabs, is established in [gaussian-locality-transfer.md](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-2/msg/gaussian-locality-transfer.md) at the same pinned snapshot. Its proof was inspected through the Gaussian Hilbert-space and fractional-precision arguments. Those inherited results should receive credit; the explicit constant and rank hierarchy are the focus of this review.

All formulas proved below are independent calculations. No external modular or conformal theorem is an assumption.

## Exact plane predictor

Use coordinates \((t,z)\in\mathbb R\times\mathbb R^2\), normalized covariance

\[
 C((t,z),(s,w))=((t-s)^2+|z-w|^2)^{-\Delta},
 \qquad 0<\Delta<1,
 \tag{2}
\]

and tangential Fourier convention \(\widehat f(k)=\int e^{-ik\cdot z}f(z)\,dz\). The plane trace exists in the covariance completion: its kernel \(C_0(z)=|z|^{-2\Delta}\) is locally integrable in two dimensions. Normal mollification of compact smooth plane tests is Cauchy in this norm, by dominated convergence or the Fourier calculation below.

For a formal point at height \(R>0\), its covariance with the trace is

\[
 b_R(z)=(R^2+|z|^2)^{-\Delta}.
\]

Define a probability density on the plane by

\[
 p_R(z)=\frac{1-\Delta}{\pi}
 \frac{R^{2-2\Delta}}{(R^2+|z|^2)^{2-\Delta}}.
 \tag{3}
\]

Its integral is one by polar integration. It satisfies the covariance normal equation

\[
 C_0*p_R=b_R.
 \tag{4}
\]

Here is a direct verification including constants. The identity

\[
 A^{-\alpha}=\frac1{\Gamma(\alpha)}
 \int_0^\infty u^{\alpha-1}e^{-uA}\,du
\]

and the two-dimensional Gaussian Fourier integral give, for \(q=|k|>0\),

\[
\begin{aligned}
 \widehat C_0(k)
 &=c_\Delta q^{2\Delta-2},
 &c_\Delta&=2^{2-2\Delta}\pi
             \frac{\Gamma(1-\Delta)}{\Gamma(\Delta)},\\
 \widehat b_R(k)
 &=\frac\pi{\Gamma(\Delta)}
   \int_0^\infty u^{\Delta-2}
      e^{-R^2u-q^2/(4u)}\,du,\\
 \widehat p_R(k)
 &=\frac{R^{2-2\Delta}}{\Gamma(1-\Delta)}
   \int_0^\infty u^{-\Delta}
      e^{-R^2u-q^2/(4u)}\,du.
\end{aligned}
 \tag{5}
\]

In the final integral set \(u=q^2/(4R^2v)\). The result is

\[
 \widehat p_R(k)
 =\frac{(q^2/4)^{1-\Delta}}{\Gamma(1-\Delta)}
   \int_0^\infty v^{\Delta-2}
      e^{-R^2v-q^2/(4v)}\,dv
 =\frac{\widehat b_R(k)}{\widehat C_0(k)},
\]

which proves (4) as a tempered-distribution identity and then as a locally integrable convolution. In particular the best linear plane-prediction representer is the trace smeared with \(p_R\). Its squared norm is

\[
\begin{aligned}
 L_R
 &=\iint p_R(z)p_R(w)|z-w|^{-2\Delta}\,dz\,dw\\
 &=\int p_R(z)b_R(z)\,dz\\
 &=\frac{1-\Delta}{\pi}R^{2-2\Delta}
      \int_{\mathbb R^2}(R^2+|z|^2)^{-2}\,dz\\
 &=(1-\Delta)R^{-2\Delta}.
\end{aligned}
 \tag{6}
\]

Positive cutoffs of \(p_R\) converge in covariance norm; finiteness of the displayed positive double integral justifies using this noncompact density in the completion. Thus (6) is not based on a fictitious point variable.

For an actual smooth compact bulk test \(f\) supported at positive distance from \(t=0\), put

\[
 p_f(z)=\int_{t>0}\!\int_{\mathbb R^2}
 f(t,u)p_t(z-u)\,du\,dt.
 \tag{7}
\]

The orthogonal projection of \(\Phi(f)\) onto the closed linear span of plane traces is exactly \(T(p_f)\). Equation (4), integrated against \(f\), proves the normal equations. If \(f_\epsilon\) is a unit-mass smooth approximation to a point \((R,0)\), with support remaining away from the plane, continuity of the represented covariance gives

\[
 \|T(p_{f_\epsilon})\|_2^2\longrightarrow L_R,
 \qquad
 \mathbb E[\Phi(f_\epsilon)\Phi(\vartheta f_\epsilon)]
   \longrightarrow(2R)^{-2\Delta}.
 \tag{8}
\]

Each variable on the left is legitimate, though the unmixed variance of \(\Phi(f_\epsilon)\) diverges as \(\epsilon\downarrow0\). This is the correct interpretation of the point limit.

At \(\Delta=1/2\), the two quantities in (8) agree. For \(\Delta>1/2\), differentiation of
\(\log[2^{2\Delta}(1-\Delta)]\) gives
\(2\log2-(1-\Delta)^{-1}<0\), so the ratio is strictly below one. The positive residual is

\[
 R^{-2\Delta}\bigl[2^{-2\Delta}-(1-\Delta)\bigr].
 \tag{9}
\]

For a Gaussian field, conditional expectation given the whole Gaussian plane trace equals this linear projection. Thus the Gaussian Riesz field in the strict target interval is not conditionally independent across the plane given that trace. For a non-Gaussian field, trace-Markov factorization would instead force a nonlinear prediction component; (9) alone cannot exclude it.

## Normal spectral measure

For \(1/2<\Delta<1\), the elementary mass identity

\[
 r^{-2\Delta}
 =\frac1{\Gamma(2\Delta-1)}
   \int_0^\infty m^{2\Delta-2}\frac{e^{-mr}}r\,dm
 \tag{10}
\]

and the tangential Fourier transform of the Yukawa kernel yield

\[
 Q_q(t)=\widehat b_{|t|}(k)
 =\frac{2\pi}{\Gamma(2\Delta-1)}
   \int_q^\infty e^{-r|t|}(r^2-q^2)^{-\rho}\,dr,
 \qquad \rho=\frac32-\Delta\in(1/2,1).
 \tag{11}
\]

The Yukawa transform is \(2\pi e^{-|t|\sqrt{q^2+m^2}}/\sqrt{q^2+m^2}\); it follows by a Gaussian-integral representation, or by solving the one-dimensional Fourier-transformed Green equation with decay at both ends. Substitution \(r=\sqrt{q^2+m^2}\) gives (11).

For every \(q>0\), set

\[
 Z_q=\int_q^\infty(r^2-q^2)^{-\rho}dr
 =\frac12q^{1-2\rho}B(\rho-1/2,1-\rho),
 \qquad
 d\nu_q(r)=Z_q^{-1}(r^2-q^2)^{-\rho}dr.
 \tag{12}
\]

The beta identity follows by \(u=q^2/r^2\). Integrability at the lower endpoint uses \(\rho<1\), and at infinity uses \(2\rho>1\). This probability has strictly positive density on the entire interval \((q,\infty)\).

The normalized temporal covariance is

\[
 M_q(t)=Q_q(t)/Q_q(0)=\int e^{-r|t|}\,d\nu_q(r).
 \tag{13}
\]

At a fixed momentum this is a spectral-fiber statement. No random variable \(\widehat\Phi(t,k)\) at a single exact momentum has been assumed.

## Strict rank and quantitative certificate

Fix distinct positive heights \(t_1,\ldots,t_N\). Define

\[
 H_{ij}=M_q(t_i+t_j),\qquad
 v_i=M_q(t_i),\qquad C=H-vv^{\mathsf T}.
 \tag{14}
\]

Then \(H\) and \(C\) are positive definite. Indeed \(H\) is the Gram matrix of \(e^{-rt_i}\) in \(L^2(\nu_q)\). A vanishing linear combination is zero on an interval, hence everywhere by analyticity. Letting \(r\to\infty\), stripping off the slowest exponential, and iterating proves all coefficients zero. Likewise \(C\) is the Gram matrix of the centered exponentials. A zero combination would make \(\sum_i a_i e^{-rt_i}\) constant; its limit at infinity is zero, reducing to the previous argument.

For arithmetic heights \(t_i=t_0+(i-1)h\), where \(t_0,h>0\), determinant expansion gives the exact formula

\[
 \det H=\frac1{N!}\int
 e^{-2t_0\sum_jr_j}
 \prod_{i<j}(e^{-hr_i}-e^{-hr_j})^2
 \prod_jd\nu_q(r_j).
 \tag{15}
\]

This follows by multiplying the two determinants of the Gram-integral formula and expanding permutations; the polynomial determinant is the ordinary Vandermonde determinant in \(e^{-hr_j}\).

Choose ordered, pairwise disjoint compact intervals
\(I_j=[\ell_j,u_j]\Subset(q,\infty)\), with \(u_i<\ell_j\) for \(i<j\), and write \(p_j=\nu_q(I_j)>0\). Integrate over all \(N!\) permutations of the product of these intervals. They cancel the prefactor in (15), giving

\[
 \det H\ge
 e^{-2t_0\sum_ju_j}\prod_jp_j
 \prod_{i<j}(e^{-hu_i}-e^{-h\ell_j})^2>0.
 \tag{16}
\]

Every mass is explicitly bounded below by

\[
 p_j\ge\frac{u_j-\ell_j}{Z_q}(u_j^2-q^2)^{-\rho}.
 \tag{17}
\]

Since \(\operatorname{tr}H\le N\),

\[
 \lambda_{\min}(H)\ge \det H/N^{N-1}.
 \tag{18}
\]

For \(N=1\), the denominator is one. The bound is intentionally conservative; its purpose is a checkable positive residual at every prescribed finite rank.

For \(t_i=ih\), \(1\le i\le N\), the Schur complement identity shows that \(\det C\) is the Gram determinant of
\(1,e^{-hr},\ldots,e^{-Nhr}\). Hence the same Vandermonde integral with \(N+1\) variables proves an explicit lower bound for \(\det C\): use \(N+1\) intervals in (16), omit the exponential prefactor, and retain the corresponding masses and squared gaps. Also \(\operatorname{tr}C\le N\), giving \(\lambda_{\min}(C)\ge\det C/N^{N-1}\).

All matrices depend continuously on \(q\) in a compact annulus \(0<q_0\le q\le q_1<\infty\). One can see this directly by scaling \(r=qu\) in (13) and dominated convergence. Therefore the least eigenvalue has a strictly positive minimum on each such annulus. This permits genuine Fourier wavepackets instead of an exact mode.

## Gaussian conditioning and the state-class boundary

Let \(X,Y\in\mathbb R^N\) and \(B\in\mathbb R^m\) be jointly centered Gaussian. If \(X\) and \(Y\) are conditionally independent given \(B\), then

\[
 \operatorname{Cov}(X,Y)
 =\operatorname{Cov}(X,B)
   \operatorname{Cov}(B)^\dagger
   \operatorname{Cov}(B,Y),
 \tag{19}
\]

where \(\dagger\) is the Moore–Penrose inverse. This is simply orthogonal Gaussian regression after restricting to the support of \(B\). Its right side has rank at most \(m\). More generally, if the left side is a positive definite \(N\)-by-\(N\) matrix \(H\) and \(m<N\), every candidate matrix \(A\) of rank at most \(m\) satisfies

\[
 \|H-A\|_{\mathrm{op}}\ge\lambda_{\min}(H).
 \tag{20}
\]

Choose a unit vector in \(\ker A\); then \(\|(H-A)u\|=\|Hu\|\ge\lambda_{\min}(H)\). The rank approximation need not be symmetric, and no unjustified positivity of a general conditional cross-covariance is used.

To use (19) **per momentum**, specify that the Gaussian boundary state consists of \(m\) jointly tangentially stationary channels and that the Gaussian conditional-projection subspace has spectral multiplicity at most \(m\) over tangential translations. Orthogonal projection onto a translation-invariant Gaussian subspace commutes with translations and decomposes in their spectral direct integral. The per-fiber regression factorization then has rank at most \(m\) for almost every momentum. Equations (14)–(18), with \(N=m+1\), exclude it. This formulation does not interpret an exact Fourier mode as a pointwise random variable.

A statement about `m boundary fields` without this covariance/decomposability requirement is insufficient. An arbitrary nonstationary encoding could mix momenta. A nonlinear boundary variable can also have infinitely many independent regression functions despite having one real coordinate; (19) does not apply to it.

There is an alternative with no spectral disintegration. Let \(h\) be a nonzero real Schwartz tangential test with Fourier support in an annulus. Let \(\eta\ge0\) be a smooth compact normal mollifier supported in \((-\epsilon,\epsilon)\). For distinct \(t_i>\epsilon\), set

\[
 f_i(t,z)=\eta(t-t_i)h(z),\qquad
 X_i=\Phi(f_i),\qquad Y_i=\Phi(\vartheta f_i).
 \tag{21}
\]

The reflected covariance matrix is

\[
 \operatorname{Cov}(X_i,Y_j)
 =\frac1{(2\pi)^2}\int |\widehat h(k)|^2
   \frac{2\pi}{\Gamma(2\Delta-1)}
   \int_{|k|}^\infty e^{-r(t_i+t_j)}
      \widetilde\eta(r)^2(r^2-|k|^2)^{-\rho}
      \,dr\,dk,
 \tag{22}
\]

where \(\widetilde\eta(r)=\int\eta(s)e^{-rs}ds>0\). The choice \(t_i>\epsilon\) supplies convergence at large \(r\). Equation (22) is again a Gram matrix of distinct exponentials against a positive measure with an interval of support, so it is strictly positive definite. Thus no \(m\)-dimensional jointly Gaussian **ordinary random vector** can screen these two \((m+1)\)-vectors. This version uses only Schwartz bulk probes and finite Gaussian regression. It excludes a finite vector, not a single boundary field with infinitely many tangential degrees of freedom.

## Ising implication and remaining hypothesis

For a finite reflection-symmetric free Ising graph, with the entire separating vertex plane conditioned on, nearest-neighbor locality and reflection give

\[
 \mathbb E[U_+U_-]
 =\|\mathbb E[U_+\mid\mathcal B]\|_2^2
 \tag{23}
\]

for reflected observables and a plane fixed pointwise by reflection. This identity is inherited and exact. A full slab has a different cross-predictor identity because reflection permutes its boundary data; it cannot be replaced by the squared norm without further argument.

To turn (23) and (9) into a contradiction for a Gaussian scaling limit requires a uniform approximation of the microscopic conditional predictor by the proposed limiting boundary state. Weak convergence, fixed-order moment convergence, trace existence, and finite-cutoff recovery do not supply this approximation. The inherited boundary-information note makes the required order of limits explicit.

The finite-rank theorem narrows one possible escape: under the conditional Gaussian Riesz branch, finitely many additional Gaussian channels per tangential momentum cannot restore exact locality. It does not prove that the actual Ising microscopic boundary admits such a finite-channel description, and does not exclude infinite-dimensional hidden Gaussian information. No non-Gaussianity conclusion for the specified critical free Ising field is claimed.

## Candidate disposition

The initial independent candidate was to derive inversion covariance from polynomial spherical reflection positivity via \(F=1+iP\). Exact comparison showed that [kelvin-reversal-route.md](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit/work/kelvin-reversal-route.md) already proves this identity and explicitly rejects treating spherical positivity as inherited from planar lattice positivity. The route was stopped without claiming new progress. The baseline [modular-shortcut.md](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit/handoff/modular-shortcut.md) likewise records the additional local geometric action needed beyond parallel-wedge Borchers relations. No modular theorem was used to bypass that missing premise.

This review was redirected to the covariance/state-realization calculation on the basis of those comparisons. A possible geometric graph-surgery obstruction and an elementary disappearing-boundary-bit example were not pursued further because they did not improve the currently identified Ising estimate.

## Canonical draft review

The first complete draft of [output/plane-rank.md](../output/plane-rank.md) was read once after synthesis. Its equations (P1)–(P21) match the approved derivation. In particular:

- The non-Gaussian conditional-magnetization limit in Section 4 is valid under its explicitly additional trace-Markov hypothesis. Mixed reflected covariances make the conditional means Cauchy in \(L^2\), even though the underlying mollified point field does not have an \(L^2\) limit.
- The finite-wavepacket measure in (P21) is valid. It is locally finite, has a positive density for rates above the Fourier-support annulus, and need not have finite total mass. The normal heights \(t_i>\epsilon\) provide the exponential integrability needed for every Gram entry.
- The Bessel normalization, the resolvent normalization in (P12), the beta normalization in (P13), the chosen scale-independent intervals, and the determinant/eigenvalue inequalities agree with the independent formulas above. The change from the exactly normalized covariance to a positive-normalization spectral kernel in Section 5 is declared and cancels in every normalized rank matrix.

Two precision repairs were requested in the synthesis, without changing its conclusion. First, the lattice identity should specify real \(F\), or explicitly include coefficient conjugation in \(\theta\). Second, the continuous OU realization should be formulated through Gaussian random measures, rather than pointwise independent modes indexed by a continuum. An explicit rigorous realization is as follows. Let \(W\) be real Gaussian white noise on \((q,\infty)\times\mathbb R\) with control \(\nu_q(dr)ds\), and set

\[
 X(t)=\int\sqrt{2r}\,e^{-r(t-s)}\mathbf1_{s\le t}\,W(dr,ds).
 \tag{24}
\]

Its covariance is \(M_q(t-u)\), by direct integration in \(s\). The boundary state is the isonormal Gaussian family

\[
 B(h)=\int h(r)\sqrt{2r}\,e^{rs}\mathbf1_{s\le0}\,W(dr,ds),
 \qquad h\in L^2(\nu_q).
 \tag{25}
\]

For \(t\ge0\), the decomposition \(X(t)=B(e^{-rt})+\) noise from \(0<s\le t\) gives conditional independence of future and past given this full infinite state. All integrands have the required square-integrable norm; no pointwise rate variable \(B(r)\) is required. This explicit construction supplies the assertion about an infinite Gaussian realization, without a separate external realization theorem.

The newly cited critical whole-plane product in the canonical draft, from Ising 3.3.3 IHR22–23a, and the projection-continuity criterion from Ising 3.3.2 were checked by the coordinator and another assigned collaborator. This reviewer did not repeat their source audit and does not extend its certification to those proofs. The analytic comparison in this review uses that interface only when stated as a hypothesis.

## Explicit decoder and the direction of the bound

The positive kernel (3) gives a natural macroscopic lattice decoder, but its convergence has a precise limitation. Let \(U_a\) be a lattice upper-half source, \(M_a=\mathbb E[U_a\mid\mathcal B_a]\), and \(D_a\) a plane-linear decoder built from the discretization of \(p_R\), or from (7) for a smooth bulk source. Suppose the relevant plane and mixed covariance convergence, with tail control or successive compact cutoffs, gives

\[
 \mathbb E[U_a\theta U_a]\to C_{\rm ref},\qquad
 \operatorname{Cov}(U_a,D_a)\to L,\qquad
 \operatorname{Var}(D_a)\to L>0.
 \tag{26}
\]

The exact conditional-product identity then implies the concrete decoder-risk limit

\[
 \mathbb E|M_a-D_a|^2
 =\mathbb E[U_a\theta U_a]
   -2\operatorname{Cov}(U_a,D_a)+\operatorname{Var}(D_a)
 \longrightarrow C_{\rm ref}-L.
 \tag{27}
\]

For the point-regression limit, this is \(d_\Delta(R)\). It is the error of this specified macroscopic linear decoder. If \(L_a\) is the **optimal** energy over all microscopic linear plane coefficients, the one-candidate variational estimate gives only

\[
 \liminf_a L_a\ge L,
 \qquad
 \limsup_a\bigl(\mathbb E[U_a\theta U_a]-L_a\bigr)
 \le C_{\rm ref}-L.
 \tag{28}
\]

Thus this decoder does not prove a positive lower bound on the genuinely nonlinear microscopic residual. An upper bound on \(L_a\), or an equivalent projection-continuity estimate, is still needed to identify that residual with (9). The signs in (28) are an important distinction between a useful explicit decoder and an unjustified optimal-prediction limit.
