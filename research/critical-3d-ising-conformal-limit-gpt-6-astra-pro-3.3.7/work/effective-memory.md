# Gaussian force and positive dynamical memory

**Unit:** Ising 3.3.7.  
**Batch:** 005.  
**Author:** effective_memory.  
**Date:** 2026-10-09 UTC.  
**Research snapshot:** 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde.  
**Status:** PASS after complete nonauthor review and the focused Corollary EM4a addendum in [effective-memory-review.md](../msg/effective-memory-review.md). The separate quantitative local-average input has passed [local-noise-review.md](../msg/local-noise-review.md).

## 1. Outcome and the connection

The starting connection was elimination of fast variables by an orthogonal projection, as in the Mori memory formalism. The exact critical Ising model supplies more structure than a formal projection identity: its local heat-bath force is a conditionally centered statistical score. That observation leads to two results.

First, every sufficiently spread-out, variance-normalized linear combination of the local forces has a Gaussian limit. It becomes independent, in characteristic functions and all controlled mixed moments, of every linear spin source whose coefficient square sum tends to zero. For smooth spatial profiles the force field converges, along the entire real mesh and with all Schwartz mixed moments, to a nondegenerate white noise. This statement concerns the force, not the spin field in the problem.

Second, the scalar orthogonal memory kernel of the original heat bath is nonnegative and screens a strictly positive fraction of the bare damping, uniformly over all sufficiently large source scales. A definite part of this screening already occurs over a fixed microscopic time interval. At the bare energy clock, a strict Laplace-transform gap rules out even convergence of the normalized two-point correlation to unit-rate exponential decay. Its initial normalized orthogonal force has the Gaussian limit just described. Gaussianity of this one random variable therefore does not justify discarding memory.

Conditionally centered central limit theorems have substantial statistical precedents. In particular, Comets–Janžura (1998) and Deb (2025) are acknowledged in Section 9. No novelty is claimed for the general principle that a conditionally centered local score can have Gaussian fluctuations at a phase transition. The contribution retained here is a direct original-state proof with signed infinite sources, the explicit force covariance from the preceding batch, decoupling from arbitrary slow linear spin sources, the complete real-mesh white-noise statement, and the positive memory estimate. No external score CLT is taken as a black box.

Every expectation is in the prescribed infinite critical free state
\(\mu=\mu_{\beta_c}^{\mathrm f}\) on the full lattice \(\mathbb Z^3\), at zero field, unit nearest-neighbor coupling, and rate one per site. Write
\[
 H=-L,\qquad
 m_x=\tanh\!\left(\beta_c\sum_{z\sim x}\sigma_z\right),\qquad
 v_x=1-m_x^2,\qquad f_x=H\sigma_x=\sigma_x-m_x.
 \tag{EM1}
\]
The closed form, its domain passage, and tail triviality are the approved original-state inputs in [semigroup-stein.md](semigroup-stein.md). The constants \(\nu,q,\kappa,k_*,C_3\) below are exactly those of [spectral-bridge.md](spectral-bridge.md), SB1–SB11:
\[
 \nu=Ev_0,\quad q>0,\quad \kappa=\nu-6q\ge k_*>0,\qquad
 M_\beta=1+6\tanh\beta_c,\quad C_3=M_\beta^2.
 \tag{EM2}
\]
The already proved strict lower bound uses the full six-neighbor lattice. It is not inferred from a finite free graph.

## 2. Exact score calculus and a uniform exponential bound

For a real \(\ell^1\) vector \(b\), set
\[
 A_b=\sum_xb_x\sigma_x,\qquad X_b=HA_b=\sum_xb_xf_x,\qquad
 S(b)=\sum_xb_x^2,\quad \delta(b)=\sup_x|b_x|.
 \tag{EM3}
\]
For each fixed \(b\) all three series needed below are uniformly convergent. The approved domain argument gives \(A_b\in D(H^{3/2})\).

Let \(B_x=1-\sigma_xm_x\), so \(0<B_x\le2\), and use
\(\delta_xF=[F(x+)-F(x-)]/2\). The conditional identities are
\[
 E[f_xF]=E[v_x\delta_xF],\qquad
 \Gamma(F,G)=\sum_x B_x\,\delta_xF\,\delta_xG,\qquad
 E\Gamma(F,G)=\mathcal E(F,G).
 \tag{EM4}
\]
In the first identity \(F\) can be any bounded function; the identities below also cover the fixed-source polynomials and exponentials, which are bounded at each fixed source.

The force derivative is local:
\[
 g_{b,x}:=\delta_xX_b
   =b_x-\sum_{y\sim x}b_y\delta_xm_y,\qquad
 |g_{b,x}|\le u_{b,x}:=|b_x|+
       \tanh\beta_c\sum_{y\sim x}|b_y|.
 \tag{EM5}
\]
Consequently
\[
 \sup_x u_{b,x}\le M_\beta\delta(b),\qquad
 \sum_x|b_x|u_{b,x}\le M_\beta S(b),\qquad
 \sum_x|b_x|u_{b,x}^2\le M_\beta^2\delta(b)S(b).
 \tag{EM6}
\]
The middle inequality follows from the \(\ell^2\) norm, six, of the nearest-neighbor adjacency operator. It is valid for signed \(b\).

### Lemma EM1: exponential integrability

For every real \(t\),
\[
 \boxed{\quad E e^{tX_b}\le
             \exp\{S(b)t^2\}.\quad}
 \tag{EM7}
\]

**Proof.** Split \(X_b=X_b^{\rm even}+X_b^{\rm odd}\). Conditionally on all odd spins, the even spins are independent and each \(f_x=\sigma_x-m_x\) is centered and has a range interval of length two. A centered random variable with range length \(2|b_x|\) obeys
\(E e^{t b_xf_x}\le e^{t^2b_x^2/2}\). One direct proof differentiates its log moment generating function twice: the second derivative is a variance under a tilt and is at most \(b_x^2\); integrate twice using its value zero and derivative zero at the origin.

Conditional independence therefore gives
\[
 E e^{2tX_b^{\rm even}}
     \le e^{2t^2\sum_{x\ {\rm even}}b_x^2}.
\]
Condition on the even spins to obtain the corresponding odd inequality. Unconditional Cauchy–Schwarz now yields
\[
 E e^{tX_b}\le
  \sqrt{E e^{2tX_b^{\rm even}}\,E e^{2tX_b^{\rm odd}}}
  \le e^{t^2S(b)}.
\]
The argument works for either sign of \(t\) and \(b_x\). For a fixed \(\ell^1\) source, apply it first to finite coefficient truncations in the same infinite Gibbs state, then use uniform convergence. The conditional product structure is the exact bipartite full-lattice Gibbs specification, not a claim of unconditioned independence. This sharper parity proof was supplied by root during the batch; the independent initial score-convexity proof gave the weaker sufficient factor \(M_\beta S(b)\). \(\square\)

In particular, bounded \(S(b)\) supplies uniform bounds on every absolute moment of \(X_b\). No mixing estimate, spectral gap, or positivity of a cross carré du champ is required.

The exact approved covariance identity is
\[
 E[f_xf_y]=\nu\mathbf1_{\{x=y\}}-
                       q\mathbf1_{\{x\sim y\}},
\]
\[
 E X_b^2=\kappa S(b)+
      q\sum_x\sum_{j=1}^3(b_{x+e_j}-b_x)^2.
 \tag{EM8}
\]
It follows that \(EX_b^2\ge\kappa S(b)\). These are covariance identities, not finite-range independence.

## 3. A signed Stein coefficient self-averages

Define
\[
 J_b=\Gamma(A_b,X_b)
  =\sum_x b_x^2 B_x
    -\sum_x\sum_{e:\,|e|_1=1}
            b_xb_{x+e}B_x\delta_xm_{x+e}.
 \tag{EM9}
\]
Every random factor in this expression is a translate of one of seven fixed bounded local functions. In particular,
\[
 EJ_b=EX_b^2,\qquad |J_b|\le2M_\beta S(b).
 \tag{EM10}
\]
The coefficient \(J_b\) need not be pointwise nonnegative.

Here is the elementary qualitative averaging fact actually needed in the first part of the theorem. If \(C_x\) are translates of a fixed bounded local observable, tail triviality gives
\[
 \omega_C(R):=\sup_{|z|_\infty>R}
                   |\operatorname{Cov}(C_0,C_z)|\longrightarrow0.
\]
Indeed, condition \(C_0\) on spins outside successively larger boxes, use reverse martingale convergence to its mean, and pair with the distant bounded \(C_z\). If real weights \(q_x\) satisfy
\(\sum|q_x|\le K\), then
\[
 \operatorname{Var}\!\left(\sum_xq_xC_x\right)
 \le C_C(2R+1)^3\,K\sup_x|q_x|+\omega_C(R)K^2.
 \tag{EM11}
\]
This follows by separating \(|x-y|_\infty\le R\) from its complement in the absolutely convergent covariance sum.

For \(q_x=b_x^2\) or \(q_x=b_xb_{x+e}\), one has
\(\sum|q_x|\le S(b)\) and \(\sup|q_x|\le\delta(b)^2\). Hence for any sequence \(b_n\in\ell^1(\mathbb Z^3;\mathbb R)\) such that
\[
 \sup_n S(b_n)<\infty,\qquad \delta(b_n)\longrightarrow0,
\]
EM9–EM11 imply
\[
 \|J_{b_n}-EX_{b_n}^2\|_2\longrightarrow0.
 \tag{EM12}
\]
The order of limits is \(n\to\infty\) at fixed \(R\), then \(R\to\infty\). Coefficients can have either sign and need not form a connected spatial region.

For the smooth profiles of Section 5, the separate same-batch [local-noise.md](local-noise.md), LN4–LN7, gives the stronger estimate
\[
 \|J_{b_N}-EX_{b_N}^2\|_2\le C N^{-1/2}.
 \tag{EM13}
\]
Its hypotheses are checked there for all weights \(b_x^2,b_xb_{x+e}\): after normalization they are bounded by
\(C N^{-3}(1+|x|_\infty/N)^{-M}\), \(M>3\). **EM13 adopts the independently approved LN4–LN7; see [local-noise-review.md](../msg/local-noise-review.md).** All qualitative limits in this manuscript also follow from the already approved tail-triviality input through EM11 and do not require this quantitative refinement.

## 4. Gaussian force independent of slow spin sources

### Theorem EM2

Let \(b_n\) be real \(\ell^1\) vectors satisfying
\[
 E X_{b_n}^2=1,\qquad \delta_n:=\delta(b_n)\longrightarrow0.
 \tag{EM14}
\]
Put \(X_n=X_{b_n}\), \(A_n=A_{b_n}\),
\(\eta_n=\|J_{b_n}-1\|_2\). Then \(S(b_n)\le1/\kappa\), \(\eta_n\to0\), and \(X_n\) converges to a standard Gaussian, with convergence of every moment.

More generally let, for a fixed finite \(m\),
\[
 Z_{n,j}=\sum_x a_{n,j,x}\sigma_x,\qquad
 a_{n,j}\in\ell^1(\mathbb Z^3;\mathbb R),\qquad
 s_{n,j}:=\sum_xa_{n,j,x}^2\longrightarrow0.
 \tag{EM15}
\]
For each fixed \(s\in\mathbb R\), \(t\in\mathbb R^m\), and all sufficiently large \(n\),
\[
 \boxed{
 \left|E e^{isX_n+i\sum_jt_jZ_{n,j}}
       -e^{-s^2/2}E e^{i\sum_jt_jZ_{n,j}}\right|
 \le C_{s,t,m,\beta_c}
       \left(\eta_n+\sum_j\sqrt{s_{n,j}}+\delta_n\right).}
 \tag{EM16}
\]
No convergence or moment hypothesis on \(Z_{n,j}\) is needed for this inequality. If \(\boldsymbol Z_n\) has a weak subsequential limit, every joint subsequential limit of \((X_n,\boldsymbol Z_n)\) is its product with a standard Gaussian.

If, in addition, for each integer \(r\) and each \(j\),
\(\sup_n E|Z_{n,j}|^r<\infty\), then for every fixed nonnegative \(k,\ell_1,\ldots,\ell_m\),
\[
 \boxed{
 \left|E\!\left[X_n^k\prod_jZ_{n,j}^{\ell_j}\right]
    -\gamma_k E\!\left[\prod_jZ_{n,j}^{\ell_j}\right]\right|
 \le C_{k,\boldsymbol\ell}
       \left(\eta_n+\sum_j\sqrt{s_{n,j}}+\delta_n\right),}
 \tag{EM17}
\]
where \(\gamma_k=E G^k\) for \(G\sim N(0,1)\). Constants in EM17 may depend on the indicated uniform moment bounds.

**Proof of the characteristic estimate.** Write \(b=b_n\), \(X=X_n\), and \(Z=\sum_jt_jZ_{n,j}\). Let \(a=\sum_jt_ja_{n,j}\), so
\[
 \|a\|_2\le\sum_j|t_j|\sqrt{s_{n,j}},\qquad
 |\Gamma(A_b,Z)|\le2\sqrt{S(b)}\|a\|_2.
 \tag{EM18}
\]
For a scalar \(U\), its two endpoint values differ by \(2\delta_xU\). The integral representation of the difference of exponentials gives the pointwise estimate
\[
 |\delta_xe^{iU}-i(\delta_xU)e^{iU}|
       \le|\delta_xU|^2.
 \tag{EM19}
\]
The exponential in the second term is evaluated at the actual endpoint configuration. The average distance of a uniform chord parameter from either endpoint is one, proving the constant in EM19.

Using EM4 with \(U=sX+Z\), EM5–EM6 and
\(\sum|b_x|a_x^2\le\delta(b)\|a\|_2^2\), one obtains
\[
 E[Xe^{isX+iZ}]
 =is\,E[J_be^{isX+iZ}]
     +i\,E[\Gamma(A_b,Z)e^{isX+iZ}]+\mathcal R_n(s,t),
\]
\[
 |\mathcal R_n(s,t)|
 \le4\delta_n\{s^2M_\beta^2S(b)+\|a\|_2^2\}.
 \tag{EM20}
\]
For \(F_n(s,t)=Ee^{isX+iZ}\), this yields
\[
 |\partial_sF_n+sF_n|
 \le |s|\eta_n+
       2\sqrt{S(b)}\|a\|_2+
       4\delta_n\{s^2M_\beta^2S(b)+\|a\|_2^2\}.
 \tag{EM21}
\]
Integrate the scalar differential equation from zero to \(s\), multiplying by \(e^{s^2/2}\). Along that interval the integrating-factor ratio is at most one after reversing the direction when \(s<0\). Bounds \(S(b)\le1/\kappa\) and \(\|a\|_2\le\sum|t_j|\sqrt{s_{n,j}}\) prove EM16, uniformly on compact \(s,t\) sets. The case \(t=0\) gives the scalar Gaussian convergence; EM7 gives convergence of all moments. Tightness and the factorized characteristic function identify any stated joint limit.

**Proof of the mixed-moment estimate.** It suffices to explain the polynomial recurrence; multiple \(Z_j\)'s give the displayed multi-index statement in exactly the same calculation. For
\(P(X,\boldsymbol Z)=X^{k-1}\prod_jZ_j^{\ell_j}\), first-order Taylor expansion between the two spin-\(x\) endpoints gives
\[
 \delta_xP
  =\partial_XP\,g_{b,x}
    +\sum_j\partial_{Z_j}P\,a_{n,j,x}
    +\mathcal D_x.
\]
The derivatives in this equation are evaluated at the actual endpoint. The remainder is bounded by a constant times
\[
 \left(u_{b,x}+\sum_j|a_{n,j,x}|\right)^2
 \left(1+|X|+\sum_j|Z_j|
          +2u_{b,x}+2\sum_j|a_{n,j,x}|\right)^{k+\sum\ell_j}.
\]
This deliberately generous power also covers degrees zero and one; their actual remainder vanishes. For all large \(n\), the deterministic shifts are uniformly bounded because \(\delta_n\to0\) and \(s_{n,j}\to0\). Hölder's inequality, EM7, and the stated moment bounds therefore control the expectation of the polynomial factor uniformly in \(x,n\). Furthermore,
\[
 \sum_x|b_x|
     \left(u_{b,x}+\sum_j|a_{n,j,x}|\right)^2
 \le C_m\delta_n\left[S(b)+\sum_js_{n,j}\right].
\]
Apply EM4, using \(B_x\le2\), and replace \(J_b\) by one using Cauchy–Schwarz and \(\eta_n\). Each cross term uses EM18 with one source. This proves
\[
 \left|
 E\!\left[X^k\prod_jZ_j^{\ell_j}\right]
 -(k-1)E\!\left[X^{k-2}\prod_jZ_j^{\ell_j}\right]
 \right|
 \le C_{k,\boldsymbol\ell}
        \left(\eta_n+\sum_j\sqrt{s_{n,j}}+\delta_n\right)
 \tag{EM22}
\]
for \(k\ge2\). For \(k=1\) the first term has the same bound, since the \(X\)-derivative is absent. For \(k=0\) there is no error. Induction in \(k\), with \(\gamma_k=(k-1)\gamma_{k-2}\), proves EM17. Fixed-source \(\ell^1\) truncation is performed before any scale limit; all coefficient remainders above are absolutely summable. \(\square\)

## 5. Full-scale white noise and the original slow source

For the positive Gaussian profile of the previous batches, define
\[
 F_N=\sum_xw_N(x)\sigma_x,\quad
 w_N(x)=e^{-|x|^2/(2N^2)},\quad V_N=EF_N^2,\quad
 W_N=E(HF_N)^2,
\]
\[
 Y_N=F_N/\sqrt{V_N},\qquad X_N=HF_N/\sqrt{W_N},
 \qquad N\ge1.
 \tag{EM23}
\]
The exact covariance EM8 and Gaussian sums give
\[
 W_N=\kappa\sum_xw_N(x)^2+q\sum_{x,j}(w_N(x+e_j)-w_N(x))^2
       \asymp N^3,
\]
\[
 \sup_x w_N(x)/\sqrt{W_N}\le CN^{-3/2}.
 \tag{EM24}
\]
The approved susceptibility lower bound and source comparison give
\[
 \sum_x\frac{w_N(x)^2}{V_N}\le C/N.
 \tag{EM25}
\]
The positive-source Lee–Yang bound gives \(Ee^{tY_N}\le e^{t^2/2}\), uniformly in \(N\). Hence EM16–EM17 apply with \(Z=Y_N\), including all mixed moments. In particular,
\[
 X_N\Rightarrow N(0,1),\qquad
 E[X_N^kY_N^\ell]-\gamma_k E[Y_N^\ell]\longrightarrow0
 \quad(N\to\infty)
 \tag{EM26}
\]
along the complete real scale, without a subsequence assumption on the law of \(Y_N\).

By the independently approved quantitative input EM13, every fixed characteristic-function difference and fixed mixed-moment difference in EM26 is bounded by \(C N^{-1/2}\). Qualitative EM26 is also proved independently of that input. More generally \(X_N\) can be paired with \(Y_{M_N}\) for **any** real \(M_N\to\infty\), with no relation between \(M_N\) and \(N\); the error in EM16–EM17 is then bounded by
\(C(\eta_N+M_N^{-1/2}+N^{-3/2})\).

### Theorem EM3: force field

For real mesh \(a>0\), put
\[
 \mathscr F_a(\varphi)
    =a^{3/2}\sum_{x\in\mathbb Z^3}\varphi(ax)f_x,
 \qquad \varphi\in\mathcal S(\mathbb R^3;\mathbb R).
 \tag{EM27}
\]
Then as \(a\downarrow0\), without extraction,
\[
 \boxed{\quad
 \mathscr F_a\ \Rightarrow\ \sqrt{\kappa}\,\mathscr W
 \quad\text{in }\mathcal S'(\mathbb R^3),\quad}
 \tag{EM28}
\]
where \(\mathscr W\) is standard real white noise. The convergence holds for the strong distribution topology, and for every Schwartz mixed moment. Thus the limiting covariance is
\(\kappa\int\varphi(u)\psi(u)\,du\), supported on coincidence as a distribution.

**Proof.** Every fixed \(\mathscr F_a\) is a random tempered distribution: \(|f_x|\le2\) and
\[
 |\mathscr F_a(\varphi)|
 \le 2a^{3/2}\sum_x|\varphi(ax)|
 \le C_a\sup_u(1+|u|)^4|\varphi(u)|.
\]
The sums are uniform limits of measurable finite sums on each individual Schwartz test; the coordinate-generated Borel structure on \(\mathcal S'\) makes the resulting map measurable.

For two Schwartz functions, EM8 and polarization give the exact covariance
\[
 \begin{split}
 E[\mathscr F_a(\varphi)\mathscr F_a(\psi)]
 &=\kappa a^3\sum_x\varphi(ax)\psi(ax)\\
 &\quad+q a^3\sum_{x,j}
   [\varphi(a(x+e_j))-\varphi(ax)]
   [\psi(a(x+e_j))-\psi(ax)].
 \end{split}
 \tag{EM29}
\]
The first term converges to \(\kappa\int\varphi\psi\); the second is \(O(a^2)\), by the fundamental theorem of calculus and summable Schwartz derivative bounds. These estimates hold at every real mesh. For nonzero \(\varphi\), the variance tends to \(\kappa\|\varphi\|_2^2>0\), so normalize the coefficient vector \(b_x=a^{3/2}\varphi(ax)\) by its actual standard deviation. Its \(\ell^2\) norm stays bounded and its maximum tends to zero. Theorem EM2 applies. A zero linear combination of tests gives the identically zero variable. Cramér–Wold therefore gives joint Gaussian convergence for every finite family, with the covariance in EM29.

For each fixed \(\varphi\), \(a^3\sum_x\varphi(ax)^2\) is uniformly bounded for \(0<a\le1\). EM7 supplies uniform exponential and hence all absolute moment bounds. Hölder's inequality gives uniform integrability for every finite mixed monomial. This proves the moment assertion.

The characteristic functional consequently tends pointwise to
\(\exp[-\kappa\|\varphi\|_2^2/2]\), which is continuous at zero in the Schwartz topology. The precise passage to probability laws on the strong dual is the classical Lévy continuity theorem, in the self-contained form of Biermé–Durieu–Wang, Theorem 2.3. Its hypotheses and Section 5 proof were checked; see Section 9. Applying it to every sequence \(a_n\downarrow0\) proves the full real-mesh assertion EM28. \(\square\)

The decoupling in EM16 also holds between any finite family of force-field tests at mesh \(a\downarrow0\) and any finite family of linear spin sources satisfying EM15, on unrelated meshes. Apply the scalar assertion to each linear combination of the force tests and then use characteristic functions. If those spin-field tests have a joint limit, the limiting force variables are independent of it.

In particular, coefficients in the **candidate original field**
\(c\,b^{3-\Delta}\sum_x\sigma_x\psi(bx)\), with \(0<\Delta<3/2\), obey
\[
 \sum_x[c\,b^{3-\Delta}\psi(bx)]^2
     =O(b^{3-2\Delta})\longrightarrow0.
 \tag{EM30}
\]
This includes every exponent allowed by the problem. Thus any such spin-field limit, if it exists, is jointly independent of the force white noise. This is a conditional consequence about an eventual spin limit; neither its existence nor its fixed normalization is proved. Mixed moments involving those candidate spin fields require their own uniform moment bounds.

If a joint field limit \((\Phi,\sqrt{\kappa}\mathscr W)\) has been established, its nondegenerate white-noise component cannot at the same time be a measurable function of \(\Phi\): a random variable measurable with respect to a sigma-field and independent of it is constant almost surely. Therefore a proposed continuum closure of this specifically normalized force as a deterministic function of the limiting static spin field would need a different normalization or additional retained variables. This statement says nothing against renormalized equations of motion at other normalizations.

## 6. Exact orthogonal dynamics on the original Hilbert space

Fix \(N\) and abbreviate \(Y=Y_N\), \(d=\langle Y,HY\rangle\),
\(m_j=\|H^{j/2}Y\|_2^2=\int\lambda^j\,d\zeta_Y(\lambda)\) for \(j=1,2,3\).
These are spectral quadratic-form moments; \(H^3Y\) is not asserted to exist.
All quantities are finite by the approved \(D(H^{3/2})\) result. In
\(\mathcal H=L^2_0(\mu)\), let
\[
 P=|Y\rangle\langle Y|,\quad Q=I-P,\quad
 r=QHY=HY-dY,\quad v=\|r\|_2^2=m_2-d^2.
 \tag{EM31}
\]
The letter \(v\) here is a scalar variance, distinct from \(v_x\) in EM1.

Define \(K\) to be the nonnegative self-adjoint operator on \(Q\mathcal H\) associated with the restricted closed form
\[
 \mathcal E_Q(u,z)=\langle H^{1/2}u,H^{1/2}z\rangle,\qquad
 u,z\in Q\mathcal H\cap D(H^{1/2}).
 \tag{EM32}
\]
This is the precise meaning of the orthogonal compression \(QHQ\); no inverse of a gapless infinite generator is introduced. The restricted form is densely defined because \(Q\) preserves the form domain and the full domain is dense. It is closed because \(Q\mathcal H\) is a closed subspace.

The vector \(r\) belongs to its form domain. Moreover
\[
 \xi:=\mathcal E_Q(r,r)=m_3-2dm_2+d^3.
 \tag{EM33}
\]
For \(u\in D(K)\), the identity
\(\mathcal E(Y,u)=\langle HY,u\rangle=\langle r,u\rangle\)
shows that \(u\in D(H)\) and
\(Hu=Ku+Y\langle r,u\rangle\).
Conversely, \(u\in D(H)\cap Q\mathcal H\) lies in \(D(K)\) with \(Ku=QHu\).
Hence \(H\), relative to \(\mathbb RY\oplus Q\mathcal H\), is the form and operator block
\[
 H=
 \begin{pmatrix}d&r^*\\r&K\end{pmatrix}.
 \tag{EM34}
\]
The off-diagonal block is bounded, of norm \(\|r\|_2\). These observations justify the following ordinary Duhamel and resolvent calculations in the infinite state.

Let
\[
 \rho_N(t)=\langle Y,e^{-tH}Y\rangle,\qquad
 k_N(t)=\langle r,e^{-tK}r\rangle.
 \tag{EM35}
\]
Then \(k_N\ge0\), and it is completely monotone on \((0,\infty)\), being the Laplace transform of the positive spectral measure of \(r\) for \(K\). It is not claimed that \(e^{-tK}\) is a Markov semigroup.

Writing \(Qe^{-tH}Y=z(t)\), the block evolution gives
\[
 z(t)=-\int_0^t e^{-(t-s)K}r\,\rho_N(s)\,ds,
\]
\[
 \boxed{\quad
 \rho_N'(t)=-d_N\rho_N(t)
       +\int_0^t k_N(t-s)\rho_N(s)\,ds,\qquad \rho_N(0)=1.
 \quad}
 \tag{EM36}
\]
The plus sign is the reversible dissipative-generator convention used here. It is derived from EM34 and is not imported from a Hamiltonian Liouville convention.

For \(s>0\), set
\[
 R_N(s)=\langle Y,(s+H)^{-1}Y\rangle,\qquad
 M_N(s)=\langle r,(s+K)^{-1}r\rangle
         =\int_0^\infty e^{-st}k_N(t)\,dt.
\]
The exact Schur complement is
\[
 \boxed{\quad
 R_N(s)=\frac1{s+d_N-M_N(s)},\qquad
 0\le M_N(s)\le d_N.
 \quad}
 \tag{EM37}
\]
Indeed \(R_N(s)\le1/s\) by \(H\ge0\), which proves the upper bound on \(M_N\). Monotone convergence as \(s\downarrow0\) gives
\[
 \int_0^\infty k_N(t)\,dt=M_N(0)\le d_N,\qquad
 M_N(0)=d_N-\frac1{\int_0^\infty\rho_N(t)\,dt},
 \tag{EM38}
\]
with \(1/\infty=0\). Thus the memory is integrable even when the source correlation time is infinite. No existence of \(K^{-1}r\) as an \(L^2\) vector is asserted.

## 7. A strictly positive screening fraction

For the source EM23, write \(S_N=\sum_xw_N(x)^2/V_N\), so
\(d_N=\nu S_N\to0\). The approved spectral estimates give
\[
 m_2\ge k_*S_N,\qquad m_2\le2d_N,\qquad
 m_3\le C_3S_N.
 \tag{EM39}
\]
For the middle inequality, use the exact covariance and the adjacency norm:
\(\|HY_N\|_2^2\le(\nu+6q)S_N\le2\nu S_N\).

Set
\[
 a_*=\frac{k_*}{2\nu},\qquad
 T_*=\frac{k_*}{4C_3},\qquad
 c_*^{\mathrm{mem}}=\frac{k_*^2}{16\nu C_3}>0.
 \tag{EM40}
\]
For all sufficiently large real \(N\), \(d_N\le k_*/(2\nu)\), so
\[
 a_*d_N\le v_N=m_2-d_N^2\le2d_N,\qquad
 0\le\xi_N\le m_3\le(C_3/\nu)d_N.
 \tag{EM41}
\]
The inequality \(\xi_N\le m_3\) follows from \(m_2\ge d_N^2\).

### Proposition EM4

For all sufficiently large real \(N\),
\[
 \boxed{\quad
 \int_0^{T_*}k_N(t)\,dt\ge c_*^{\mathrm{mem}}d_N.
 \quad}
 \tag{EM42}
\]
At every \(s\ge0\), interpreting \(M_N(0)\) by EM38,
\[
 \boxed{\quad
 \frac{M_N(s)}{d_N}
 \ge \frac{a_*^2}{2s+C_3/\nu}.
 \quad}
 \tag{EM43}
\]
In particular, with \(p_*=k_*^2/(4\nu C_3)\in(0,1)\),
\[
 \int_0^\infty\rho_N(t)\,dt
       \ge\frac1{(1-p_*)d_N}.
 \tag{EM44}
\]

**Proof.** The spectral inequality \(e^{-t\lambda}\ge1-t\lambda\) gives
\[
 k_N(t)\ge v_N-t\xi_N\ge a_*d_N/2
       \quad(0\le t\le T_*).
\]
Integration proves EM42 with the displayed constants. Spectral Cauchy–Schwarz gives, for \(s>0\),
\[
 v_N^2\le
   \langle r,(s+K)^{-1}r\rangle
   \langle r,(s+K)r\rangle
   =M_N(s)(sv_N+\xi_N).
\]
Insert EM41 to prove EM43, then pass monotonically to \(s=0\).
At zero, EM43 gives \(M_N(0)\ge p_*d_N\); EM38 proves EM44. Since \(k_*\le\nu\le1\) and \(C_3\ge1\), one has \(p_*\le1/4\), so its denominator is positive. \(\square\)

This is an all-scale original-model constraint. It adds a strict factor to the elementary correlation-time lower bound \(1/d_N\), while also locating a definite amount of the compensating memory at a fixed microscopic time. It neither proves a sharp dynamic exponent nor says what fraction of the remaining memory is slow.

### Corollary EM4a: failure of unit-rate exponential covariance at the bare clock

For every fixed real \(z>0\), along all real \(N\to\infty\),
\[
 \boxed{\quad
 \liminf_{N\to\infty}
  \int_0^\infty e^{-z\tau}\rho_N(\tau/d_N)\,d\tau
 \ge \frac1{z+1-p_*}
 >\frac1{z+1},\qquad
 p_*=\frac{k_*^2}{4\nu C_3}\in(0,1/4].
 \quad}
 \tag{EM44a}
\]
In particular, no subsequence of these bare-clock correlations can converge to
\(e^{-\tau}\) for every \(\tau\ge0\), or even for Lebesgue-almost every
\(\tau\ge0\). Thus this is a weak two-point obstruction beyond failure of an
unfiltered approximate eigenfunction in \(L^2\).

**Proof.** The scale \(d_N>0\) tends to zero by EM39. Changing variables and using
EM37 gives, for every sufficiently large real \(N\),
\[
 \begin{aligned}
 \int_0^\infty e^{-z\tau}\rho_N(\tau/d_N)\,d\tau
 &=d_NR_N(zd_N)\\
 &=\frac1{z+1-M_N(zd_N)/d_N}\\
 &\ge\frac1{z+1-a_*^2/(2zd_N+C_3/\nu)}.
 \end{aligned}
 \tag{EM44b}
\]
The last substitution is uniform in the varying argument \(s=zd_N\), because
EM43 holds for every \(s\ge0\) with the same constants and the same lower
threshold for \(N\). The exact denominator is at least \(z>0\) by
\(M_N(s)\le d_N\). The displayed comparison denominator is at least
\(z+1-p_*\ge z+3/4>0\), so inversion preserves the required inequality.
Letting \(N\to\infty\) proves EM44a.

The spectral representation of \(\rho_N\) gives \(0\le\rho_N(t)\le1\).
If the correlations converged to \(e^{-\tau}\) almost everywhere along any
subsequence, dominated convergence with dominating function \(e^{-z\tau}\)
would give the limit \(1/(z+1)\), contradicting EM44a. \(\square\)

The same estimate rules out a stationary, unit-variance, unit-rate
Ornstein–Uhlenbeck finite-dimensional limit of
\(Y_N(\sigma_{\tau/d_N})\) for the original heat-bath process: stationarity
and the approved bound \(EY_N^4\le3\) give a uniform second-moment bound of
three for every two-time product. Those products are uniformly integrable, so
such finite-dimensional convergence would imply the excluded two-point limit.
This corollary does not rule out a different limiting rate, another clock,
corrected sources, or Gaussian processes with memory.

The initial orthogonal force is compatible with the first part of this manuscript. Put
\[
 \widehat R_N=r_N/\sqrt{v_N}.
\]
Since \(v_N/m_2=1-O(d_N)\) and \(d_N/\sqrt{v_N}=O(\sqrt{d_N})\), one has
\[
 \|\widehat R_N-X_N\|_2\longrightarrow0.
 \tag{EM45}
\]
Thus \(\widehat R_N\) also tends to a standard Gaussian independent of every weak limit of \(Y_N\). This proves no Gaussian process theorem for the orthogonal evolution or for the actual time-indexed heat-bath force.

## 8. What the new mechanism does not supply

The original non-Gaussian amplitude lives at a smaller coupling scale than the leading independent Gaussian noise. Let
\[
 D_N=3-EY_N^4,\qquad
 \alpha_N=d_N/\sqrt{v_N},\qquad
 \Gamma_N=\Gamma(Y_N,Y_N).
\]
The approved exact cubic identity SB28, merely rewritten, says
\[
 \frac{E[\widehat R_N(Y_N^3-3Y_N)]}{\alpha_N}
 =D_N+
    3\operatorname{Cov}(\Gamma_N/d_N,Y_N^2)
    -2\frac{\sum_xa_{N,x}^4}{\sum_xa_{N,x}^2}.
 \tag{EM46}
\]
Here \(\alpha_N\asymp\sqrt{d_N}\to0\). The final two terms tend to zero by the already approved input; the independently approved local-noise.md gives explicit \(O(N^{-1/2})\) error. EM26 and EM45 remove a leading-order fast correlation. They do not determine the sign or amplitude after division by \(\alpha_N\). Equation EM46 is recorded as an inherited interface, not counted as a new proof of a fourth-deficit bound.

The retained failed or insufficient candidates are:

- **Large raw force implies non-Gaussianity.** Its leading normalized law is Gaussian and independent of the slow field. The diverging force norm proved in the preceding batch is not by itself a non-Gaussian certificate.
- **Gaussian orthogonal force permits a Markov closure.** EM44a rules out the unit-rate exponential covariance at the bare energy clock, even though the initial force is asymptotically Gaussian. Only the one-time force limit has been proved; temporal closure would require further information about the retained memory.
- **The Stein coefficient is a probability density.** It is generally signed. On the finite six-leaf star, with \(\tanh J=4/5\), uniform source coefficients one, center spin plus, and three plus and three minus leaves, direct substitution gives
  \[
  \Gamma(A,HA)=-19/5+6(21/41)=-149/205<0.
  \]
  This finite configuration is only a counterexample to the proposed pointwise-positivity shortcut. The proof above never assumes that sign, and it is not a counterexample to any critical full-lattice assertion.
- **A positive screening fraction is complete screening.** EM43 gives a fixed fraction, not \(M_N(0)/d_N\to1\). The existing response bounds do not supply the latter conclusion or a positive \(D_N\). An additional comparison between the effective slow friction and \(d_N\) would be needed.
- **A force white noise is the required continuum Ising field.** Its normalization \(a^{3/2}\) and contact covariance concern \(f_x=\sigma_x-m_x\). The problem asks for a different spin observable, an unknown exponent, non-Gaussianity, full OS axioms, and Möbius covariance. None is replaced by EM28.

The most concrete unresolved continuation is to control the order-\(\alpha_N\) conditional correlation in EM46 after the leading Gaussian force has been removed, together with the slow part of the exact memory. Neither an independent Gaussian leading sector nor a positive total memory supplies that signed lower gap.

## 9. Provenance and verification boundary

The complete ENTRY.md, input/problem.md and input/README.md, and the root AGENTS.md were read before research. Other units were not modified. The following are the exact adopted own-unit sources:

- spectral-bridge.md, SHA256 602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5: SB1–SB11 for the full-lattice force covariance, \(\kappa\ge k_*\), the third moment and fixed-\(\ell^1\) domain; SB28 for the explicitly inherited EM46.
- semigroup-stein.md, SHA256 ae100f70e133d9716f984307814af35b4d681bc24aade83461141074d4cf9c22: the already reviewed original closed heat-bath form, tail triviality, and positive-source moment bound.
- scale-density.md, SHA256 09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1: SD13–SD14 and the approved critical susceptibility lower bound, used only for the source estimates EM24–EM25.
- local-noise.md, same batch, reviewed mathematical draft SHA256 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a: complete manuscript read, with LN4–LN7 supplying the quantitative refinement EM13. The complete nonauthor [local-noise-review.md](../msg/local-noise-review.md), SHA256 fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf, was then read and closes the adoption condition. Its final status copy has SHA256 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd; root recorded that reversing its two status edits exactly restores the reviewed draft.

Primary literature was browsed after the candidate formation:

1. Francis Comets and Martin Janžura, *A central limit theorem for conditionally centred random fields with an application to Markov fields*, Journal of Applied Probability 35 (1998), 608–621, [publisher page](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/central-limit-theorem-for-conditionally-centred-random-fields-with-an-application-to-markov-fields/E4570FD184935C673179BA6CA2A20621), DOI 10.1239/jap/1032265209. The publisher abstract and bibliographic record were read; the paywalled complete proof was not. Its known conditional-centering antecedent is credited; its theorem is not adopted.
2. Nabarun Deb, *Pivotal CLTs for Pseudolikelihood via Conditional Centering in Dependent Random Fields*, [arXiv:2510.04972v1](https://arxiv.org/pdf/2510.04972), dated 6 October 2025 in the retrieved PDF. Section 2 assumptions and Theorems 2.1–2.2, Remark 2.2, and the pairwise Ising Theorem 5.1 were read to check prior scope. They concern conditional score statistics and random studentization, including dense regimes. The 73-page complete combinatorial proof was not audited, and no conclusion here relies on it.
3. Hermine Biermé, Olivier Durieu and Yizao Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, [arXiv:1706.09326v1](https://arxiv.org/pdf/1706.09326), dated 28 June 2017 in the retrieved PDF. The definitions of strong and weak dual topologies and common Borel structure, Theorem 2.3, its equivalent Theorem 5.1, and the complete Section 5 proof with Lemmas 5.2–5.3 were read. Only its standard continuity theorem is adopted in EM28. The paper attributes the general theorem to Fernique and Meyer.
4. Hazime Mori, *Transport, Collective Motion, and Brownian Motion*, Progress of Theoretical Physics 33 (1965), 423–455, [publisher page](https://academic.oup.com/ptp/article/33/3/423/1925580), DOI 10.1143/PTP.33.423. The publisher record and abstract identify the projection/memory antecedent. No Hamiltonian sign, finite-dimensional approximation, or unbounded-operator theorem from that source is used: EM31–EM38 give the complete dissipative self-adjoint construction needed here.

All asymptotic assertions are analytic. The small [exact-arithmetic checker](../check/effective_memory.py), with its [saved result](../check/effective_memory.json), passed 80 score-polynomial identities, 3,520 endpoint polynomial expansions, 12 Schur-complement values and their positivity/Cauchy bounds, 20 memory Taylor identities, and the one negative cross-coefficient configuration. It does not simulate the critical model or retest the preceding batch's Walsh and spectral calculations. The nonauthor [effective-memory-review.md](../msg/effective-memory-review.md), including its focused Corollary EM4a addendum, passes the complete mathematical manuscript and closes the quantitative local-average dependency. Review identities and the domain-notation clarification are retained in the handoff record.

The full original conformal-limit question remains open.
