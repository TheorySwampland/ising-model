# B16 MC: the magnetic crossover and a variance-defined boundary radius

Unit: Ising 3.3.6. Author: b16_magnetic. Research date: 2026-10-09 UTC. Fixed peer intake: 3574fcc6fcd9a6843a62c0be5bbbef6c3176560b. Status: complete author manuscript, awaiting a separate complete nonparticipant review.

The primary question is the fixed-amplitude physical response condition MR23. This note does not prove that condition. It identifies an actual magnetic crossover whose bounded normalized position is exactly the missing condition, proves that MR23 would force a stronger all-real-scale susceptibility lower bound than the currently adopted \(4/3\) estimate, and supplies a local boundary formulation that remains uniform over every variance-retaining ordinary free domain. The latter formulation is then applied to the original one-current domain \(S_n\).

A useful new geometric object is the largest local free-response radius \(L_R(\gamma)\) whose contribution is at most \(\gamma\) of the original Gaussian-source variance. For each fixed \(0<\gamma<1\), it obeys
\[
 c_\gamma\sqrt{\chi(R)}\le L_R(\gamma)\le C_\gamma R
\]
on every sufficiently large real scale. On a set of real scales of any prescribed lower logarithmic density less than \(2/3\), its lower bound improves to \(\lambda R\). The unresolved amplitude is the plus-boundary response at this same physical radius.

The local GHS boundary envelope, its exact one-variable optimizer, and the prescribed-gain counting argument have explicit prior sources in the equal-status Ising 3.3.9 real-response and magnetic-scale manuscripts. Their compact-source results are credited, not counted again as discoveries here. The additions developed below are the crossover and its all-scale obstruction, the variance-defined radius with its deterministic \(O(R)\) upper bound from the actual SD domain, the uniform finite-domain and full Gaussian formulations, and a finite-input certificate with an explicit Gaussian tail.

## 1. Original field and the fixed-scale response

Keep the prescribed nearest-neighbor zero-field critical free state on \(\mathbb Z^3\), and write \(G(x)=E(\sigma_0\sigma_x)\). At each real \(R\ge1\), define
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 W_R=\sum_x w_R(x),\quad
 X_R=\sum_x w_R(x)\sigma_x,\quad C_R=E X_R^2,
\]
\[
 \delta_R=\frac{3C_R^2-E X_R^4}{2C_R^2},\qquad
 q_R=\frac{C_R}{W_R^2},\qquad
 \chi(R)=\sum_{|x|_\infty\le\lfloor R\rfloor}G(x).
 \tag{MC1}
\]
The Gaussian source is the original full source. For a nonempty finite induced set \(S\), let \(E_S\) be the ordinary zero-field free Ising law on \(S\) at the original coupling \(\beta_c\), and set
\[
 X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x,\quad
 C_{S,R}=E_SX_{S,R}^2,\quad r_{S,R}=C_{S,R}/C_R,\quad
 \delta_{S,R}=\frac{3C_{S,R}^2-E_SX_{S,R}^4}{2C_{S,R}^2}.
 \tag{MC2}
\]
Empty domains have \(C_{S,R}=\delta_{S,R}=0\). They never belong to a positive variance-retention event.

The already proved Gaussian comparisons and physical current estimate give
\[
 W_R\asymp R^3,\qquad C_R\asymp R^3\chi(R),\qquad
 \chi(R)\to\infty,\qquad C_R\le K R^5.
 \tag{MC3}
\]
Thus \(C_R/W_R\to\infty\). Let
\[
 m_c(h)=\langle\sigma_0\rangle_{\beta_c,h}^{+},\qquad h>0,
 \tag{MC4}
\]
where \(h\sum_x\sigma_x\) is the magnetic term in the Gibbs exponent. No extra \(\beta_c\) is included. The established critical continuity gives \(m_c(h)\downarrow0\) as \(h\downarrow0\). Positive-field analyticity and GHS give continuity and concavity on the positive ray.

For the full source or for one of the finite-domain sources, use its own variance \(C\) and deficit \(\delta\), and define the actual source response
\[
 M_X(h)=\frac{d}{dh}\log E e^{hX}.
\]
The finite all-amplitude inequality LC7 and the physical comparison MR12 give
\[
 M_X(h)\ge\frac{Ch}{1+\delta Ch^2/3},
 \qquad
 M_{X_{S,R}}(h)\le W_Rm_c(h).
 \tag{MC5}
\]
Both statements also hold for the full \(X_R\).

For completeness, that last extension of the response itself is at fixed \(R,h\). Exhaust the free state by finite free boxes, with the actual Gaussian source restricted to each box. For a fixed source cutoff, finite spin marginals converge. Removing that cutoff changes \(X\) by at most its deterministic \(\ell^1\) tail. The functions \(e^{hx}\), \(x e^{hx}\), \(x^2\) and \(x^4\) are uniformly Lipschitz on \([-W_R,W_R]\), for this fixed \(R,h\). Consequently the Laplace transform, its first derivative and the second and fourth moments converge. Their Laplace denominators are at least one by zero-field spin-flip symmetry. Passing the finite MC5 inequalities therefore proves the claimed full-source statements. No field derivative of a thermodynamic homogeneous pressure is interchanged with a zero-field volume limit, and no infinite normalized Lee–Yang product is postulated.

## 2. An exact magnetic crossover

Define the homogeneous response quotient
\[
 Q(h)=\frac{m_c(h)}h,\qquad h>0.
\]
It is nonincreasing: concavity and \(m_c(0+)=0\) imply \(m_c(a)/a\ge m_c(b)/b\) for \(0<a<b\). Moreover
\[
 Q(h)\longrightarrow\infty\quad(h\downarrow0),\qquad
 Q(h)\longrightarrow0\quad(h\to\infty).
 \tag{MC6}
\]
The second assertion follows from \(m_c(h)\le1\). For the first, fix a finite free box containing the origin. Homogeneous magnetic monotonicity bounds its center mean by \(m_c(h)\). Dividing by \(h\) and letting \(h\downarrow0\) bounds the lower limit of \(Q\) by the finite free center susceptibility. These susceptibilities increase to the divergent critical susceptibility, proving MC6. This argument does not require a rate.

For \(0<\theta<1\), define
\[
 h_R(\theta)=
 \inf\left\{h>0:Q(h)\le\theta C_R/W_R\right\},
 \qquad u_R(\theta)=\sqrt{C_R}\,h_R(\theta).
 \tag{MC7}
\]
Continuity, monotonicity and MC6 imply \(0<h_R(\theta)<\infty\), and
\[
 Q(h_R(\theta))=\theta C_R/W_R.
 \tag{MC8}
\]
Strict monotonicity is unnecessary. The sublevel set is the closed ray beginning at the displayed infimum, even if \(Q\) has a plateau. Since \(C_R/W_R\to\infty\), \(h_R(\theta)\to0\) through all real scales: at every fixed \(a>0\), its defining threshold eventually exceeds the finite number \(Q(a)\).

**Theorem 1.** For each fixed \(0<\theta<\eta<1\), every finite \(S\) with \(r_{S,R}\ge\eta\) satisfies
\[
 \boxed{\quad
 \delta_{S,R}\ge
 \frac3{u_R(\theta)^2}
       \left(\frac1\theta-\frac1{r_{S,R}}\right)
 \ge
 \frac3{u_R(\theta)^2}
       \left(\frac1\theta-\frac1\eta\right).
 \quad}
 \tag{MC9}
\]
The full source satisfies
\[
 \boxed{\quad
 \delta_R\ge\frac{3(1-\theta)}{\theta\,u_R(\theta)^2}.
 \quad}
 \tag{MC10}
\]

**Proof.** At \(h=h_R(\theta)\), MC8 gives \(W_Rm_c(h)=\theta C_Rh\). Apply the two MC5 bounds to the same finite source:
\[
 \frac{rC_Rh}{1+\delta_SrC_Rh^2/3}
 \le\theta C_Rh.
\]
Cancelling the positive factor and rearranging gives
\(\delta_S\ge3(1/\theta-1/r)/(C_Rh^2)\). The last inequality in MC9 follows from \(r\ge\eta\). The already justified full-source response passage gives MC10 with \(r=1\). \(\square\)

Since \(0\le\delta_R\le1\), one also obtains the useful consistency bound
\[
 u_R(\theta)^2\ge3(1-\theta)/\theta.
 \tag{MC11}
\]
The crossover cannot enter an arbitrarily small normalized field window.

The exact relationship to MR23 is
\[
 E_R(u):=\frac{W_Rm_c(u/\sqrt{C_R})}{u\sqrt{C_R}}
       =\frac{W_R}{C_R}Q(u/\sqrt{C_R}),
\qquad
 E_R(u)\le\theta\ \Longleftrightarrow\ u\ge u_R(\theta).
 \tag{MC12}
\]
Thus the existence of a fixed \(\theta<1\) and an eventually bounded \(u_R(\theta)\) is equivalent to MR23's existence of a fixed-amplitude homogeneous response separation, allowing its fixed amplitude to be enlarged to at least two. This is an equivalence for the stated physical comparator, not a claim that non-Gaussianity itself is equivalent to it. A positive Binder floor may conceivably be proved by a different mechanism.

The crossover envelope dominates the earlier explicit LC modulus. Write \(m_R=m_c(W_R/C_R)\). If \(m_R\le\theta\), choose \(\widehat h=m_RW_R/(\theta C_R)\). Then \(\widehat h\le W_R/C_R\), so \(m_c(\widehat h)\le m_R\) and \(Q(\widehat h)\le\theta C_R/W_R\). Hence
\[
 h_R(\theta)\le\frac{m_RW_R}{\theta C_R},\qquad
 \delta_R\ge3\theta(1-\theta)\frac{q_R}{m_R^2}.
 \tag{MC13}
\]
At \(\theta=1/2\), this recovers exactly LC11. No new continuity-only improvement is claimed from this recovery; the unknown is now the actual crossover position rather than a nonoptimal explicit trial field.

## 3. An all-scale condition already forced by MR23

The classical mean-field lower response bound gives constants \(c,h_0>0\) such that
\[
 m_c(h)\ge c h^{1/3}\qquad(0<h\le h_0).
 \tag{MC14}
\]
This is the Aizenman–Barsky–Fernández bound, with a short proof in Duminil-Copin–Tassion, Proposition 2.3 and Section 2.6. Only the small positive-field statement is used. A global inequality \(m_c(h)\ge ch^{1/3}\) at arbitrarily large \(h\) would conflict with \(m_c\le1\), and is not imported from the abbreviated wording of that proposition.

For fixed \(\theta\), \(h_R(\theta)\to0\). Inserting MC14 into MC8 gives
\[
 \theta\frac{C_R}{W_R}h_R(\theta)
 \ge c h_R(\theta)^{1/3},
\]
and therefore
\[
 \boxed{\quad
 u_R(\theta)\ge
 c_\theta\frac{W_R^{3/2}}{C_R}
 \ge c'_\theta\frac{R^{3/2}}{\chi(R)}
 \quad\text{for all sufficiently large real }R .
 \quad}
 \tag{MC15}
\]
Consequently MR23 would imply
\[
 \boxed{\quad
 C_R\ge c W_R^{3/2},\qquad
 \chi(R)\ge c'R^{3/2}
 \quad\text{on every sufficiently large real scale.}
 \quad}
 \tag{MC16}
\]
In particular, any sequence with \(\chi(R_j)/R_j^{3/2}\to0\) would force \(u_{R_j}(\theta)\to\infty\) for every fixed \(\theta<1\), ruling out this fixed homogeneous-response separation along that sequence.

The adopted all-scale bound \(\chi(R)/R^{4/3}\to\infty\) does not give MC16. The bubble-divergence consequence \(\limsup\log\chi(R)/\log R\ge3/2\), proved in the existing susceptibility note, also does not give it. The comparison is about the all-scale quantifier and the constant, not only a formal exponent. Nothing here asserts that such a low-susceptibility sequence actually exists for the Ising model, or that MC16 would suffice for MR23.

## 4. Local boundary response on every actual finite free domain

For an integer \(L\ge1\), let \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), and define
\[
 b_L=\langle\sigma_0\rangle_{\Lambda_L,\beta_c,0}^{+}>0,\qquad
 Q_L(z)=\mathbf1_{\Lambda_L}(z)
           \langle\sigma_0\sigma_z\rangle_{\Lambda_L,\beta_c,0}^{\mathrm f}.
\]
Here plus boundary means the original nearest-neighbor couplings to fixed exterior plus spins. Put
\[
 B_{R,L}(S)=\sum_{x,y\in S}w_R(x)w_R(y)Q_L(y-x),\qquad
 B_{R,L}=\sum_{x,y}w_R(x)w_R(y)Q_L(y-x).
 \tag{MC17}
\]
All these sums are finite or absolutely convergent. Entrywise positivity gives \(B_{R,L}(S)\le B_{R,L}\le C_R\). It does not give \(B_{R,L}(S)\le C_{S,R}\), since the local full cube may contain couplings absent from \(S\). The needed strict slope condition is always stated separately.

**Lemma 2.** For every finite \(S\), every \(h\ge0\), and every integer \(L\ge1\),
\[
 M_{X_{S,R}}(h)\le W_{S,R}b_L+hB_{R,L}(S)
                  \le W_Rb_L+hB_{R,L},
 \qquad W_{S,R}=\sum_{x\in S}w_R(x).
 \tag{MC18}
\]
The full-source response satisfies \(M_{X_R}(h)\le W_Rb_L+hB_{R,L}\).

**Proof.** Fix \(x\in S\). Condition on the spins of \(S\) outside \(x+\Lambda_L\). FKG first replaces the resulting boundary spins by plus. The graph inside is \(S\cap(x+\Lambda_L)\), and its fields are nonnegative after that replacement. Add missing vertices with zero source field and then the missing nonnegative couplings to complete \(x+\Lambda_L\); add its remaining plus-boundary couplings as well. GKS bounds the original conditional mean at \(x\) by the full local plus-box mean with source fields \(h w_R(y)\mathbf1_{y\in S}\). No covariance comparison under addition of couplings is used in this step.

At zero source field, this upper mean is \(b_L\). Differentiate it along the indicated source ray. GHS, now in a ferromagnetic pair system with nonnegative fields, permits lowering the source and plus-boundary fields to zero in every pair covariance. Its derivative is therefore at most
\(\sum_{y\in S}w_R(y)Q_L(y-x)\). Integrating in \(h\), multiplying by \(w_R(x)\), and summing \(x\in S\) proves the first inequality. Positivity gives the second. Repeated derivative labels cause no exception to GHS.

For the full source, pass the finite ordinary free boxes at fixed \(R,L,h\), using the fixed-scale response and moment argument in Section 1 and the dominated convergence of the summable nonnegative source sums. \(\square\)

This is the 3.3.9 local magnetic envelope, with the graph-completion step and source passage made explicit for arbitrary \(S\) and the full Gaussian source. Its general magnetic strategy, FKG-before-GHS order and local free slope retain their original attribution.

Define the prior optimizer
\[
 H(\rho)=\max_{s\ge0}\left[\frac{s}{1+s^2}-\rho s\right],
 \qquad0\le\rho<1.
\]
Its value is positive and nonincreasing, and
\[
 y_\rho=\frac{2(1-\rho)}{1+2\rho+\sqrt{1+8\rho}},\qquad
 H(\rho)=\frac{2y_\rho^{3/2}}{(1+y_\rho)^2}.
 \tag{MC19}
\]
The maximizing \(s=\sqrt{y_\rho}\) solves \(\rho=(1-y_\rho)/(1+y_\rho)^2\). In particular \(H(0)=1/2\), and evaluation at \(s=1/\sqrt3\) gives \(H(\rho)\ge1/(4\sqrt3)\) whenever \(\rho\le1/2\).

Combining MC5 and MC18 exactly as in the credited optimizer gives
\[
 \delta_{S,R}\ge
 3H\!\left(\frac{B_{R,L}(S)}{C_{S,R}}\right)^2
       \frac{C_{S,R}}{W_{S,R}^2b_L^2}
 \quad\text{if }B_{R,L}(S)<C_{S,R}.
 \tag{MC20}
\]
Indeed, put \(k=\delta_SC_S/3>0\), set \(s=\sqrt{k}h\), and subtract the linear slope from the Jensen lower response. Its supremum is \(C_SH(\rho)/\sqrt{k}\); the intercept is at least that number, proving MC20. Positivity of the finite deficit follows from the finite Lee–Yang product; the full deficit is positive by MC10, so the same calculation applies there.

Thus, for \(0<\eta<1\), \(0\le\rho_0<1\), and
\(B_{R,L}\le\rho_0\eta C_R\), every \(S\) with \(r_{S,R}\ge\eta\) obeys
\[
 \boxed{\quad
 \delta_{S,R}\ge
 3H(\rho_0)^2\eta\,\frac{q_R}{b_L^2}.
 \quad}
 \tag{MC21}
\]
For the convenient cutoff \(B_{R,L}\le\eta C_R/2\), the coefficient is at least \(\eta/16\). These are the original domain deficits, with their actual conditional variances.

## 5. A radius defined by the actual source variance

For fixed \(0<\gamma<1\) and sufficiently large real \(R\), define
\[
 L_R(\gamma)=\max\{L\in\mathbb N:L\ge1,\ B_{R,L}\le\gamma C_R\}.
 \tag{MC22}
\]
This radius uses original-model quantities and an unchanged source. The maximum is well defined. The kernels \(Q_L\) increase pointwise in \(L\), so \(B_{R,L}\) increases to \(C_R\) by the free-state limit and dominated convergence. On the other hand \(B_{R,1}\le W_R\chi(1)=o(C_R)\), so the admissible set is nonempty for all sufficiently large \(R\), and bounded because \(\gamma<1\).

**Theorem 3.** For each fixed \(0<\gamma<1\), there are \(c_\gamma,C_\gamma>0\) such that
\[
 \boxed{\quad
 c_\gamma\sqrt{\chi(R)}\le L_R(\gamma)\le C_\gamma R
 \quad\text{for all sufficiently large real }R.
 \quad}
 \tag{MC23}
\]

**Proof of the lower bound.** Since \(w_R\le1\) and \(Q_L\le G\),
\[
 B_{R,L}\le W_R\sum_z Q_L(z)\le W_R\chi(L).
\]
MC3 and the infrared bound \(\chi(L)\le C(L+1)^2\) give a fixed \(A\) with
\[
 \frac{B_{R,L}}{C_R}\le A\frac{\chi(L)}{\chi(R)}
                         \le A'\frac{(L+1)^2}{\chi(R)}.
 \tag{MC24}
\]
Choose \(L=\lfloor a_\gamma\sqrt{\chi(R)}\rfloor\) with \(a_\gamma>0\) sufficiently small. Since \(\chi(R)\to\infty\), \(L\ge1\) eventually, and this ratio is at most \(\gamma\). A smaller constant absorbs the integer floor.

**Proof of the upper bound.** Use the same original vacuum-current domain \(S_n\) as MR2/SD. It is a subset of \(\Lambda_{n-1}\), and its proved relative variance retention is
\[
 E^\varnothing C_{S_n,R}\ge(1-KR/n)C_R,\qquad n\ge8R.
\]
Finite free-volume monotonicity gives
\(C_{\Lambda_{n-1},R}\ge E^\varnothing C_{S_n,R}\). If \(x,y\in\Lambda_{n-1}\), then \(x+\Lambda_{2n}\) contains \(\Lambda_{n-1}\). Therefore its free covariance \(Q_{2n}(y-x)\) is at least the free covariance on \(\Lambda_{n-1}\). Sum over the original positive weights in this inner cube:
\[
 B_{R,2n}\ge C_{\Lambda_{n-1},R}
       \ge(1-KR/n)C_R.
 \tag{MC25}
\]
Choose an integer \(n\ge8R\) and \(n\ge2KR/(1-\gamma)\), with \(n=O_\gamma(R)\). Then \(B_{R,2n}\ge(1+\gamma)C_R/2>\gamma C_R\), so \(L_R(\gamma)<2n\). This proves the upper bound. \(\square\)

In particular the local boundary comparison can be evaluated at a deterministically chosen physical radius that diverges, but never grows faster than the source scale. For all variance-retaining domains, take \(\gamma=\eta/2\) in MC21:
\[
 \boxed{\quad
 \delta_{S,R}\ge
 \frac{\eta}{16}\frac{q_R}{b_{L_R(\eta/2)}^2},
 \qquad r_{S,R}\ge\eta.
 \quad}
 \tag{MC26}
\]
The missing amplitude is now the single dimensionless number
\[
 A_R(\eta)=\frac{W_R b_{L_R(\eta/2)}}{\sqrt{C_R}}.
 \tag{MC27}
\]
An eventual upper bound on \(A_R(\eta)\) would give a fixed Binder floor in every such domain. The proof establishes neither that bound nor an equivalence between it and MR23's homogeneous comparator.

## 6. Fixed physical fractions on many real scales

For clarity, the fixed-fraction gain count is reproduced with its attribution. For a measurable set \(\mathcal E\subset[1,\infty)\), write \(\underline{\operatorname{dens}}_{\log}\mathcal E=\liminf_{T\to\infty}(\log T)^{-1}\int_{\mathcal E\cap[1,T]}dR/R\). The original critical susceptibility satisfies
\[
 \chi(N)\ge cN^{4/3},\qquad
 \frac{\chi(L)}{L^2}\le C_{\rm IR}\frac{\chi(\ell)}{\ell^2}
 \quad(L\ge\ell\ge1,\ L,\ell\in\mathbb N).
 \tag{MC28}
\]
The first is the completely read existing susceptibility proof and adoption review. The second is the credited Aizenman–Duminil-Copin sliding infrared theorem, valid for nearest-neighbor models in \(d>2\) and \(\beta\le\beta_c\). No four-dimensional triviality theorem is imported.

Fix \(\gamma\in(0,1)\) and \(0<\zeta<2/3\). By MC24, choose a fixed \(A\ge1\) with \(B_{R,L}/C_R\le A\chi(L)/\chi(R)\), and put \(a=\log(A/\gamma)>0\). For an integer \(m\), write \(q=2^m\), \(N_j=q^j\), and
\[
 d_j=\log\frac{\chi(N_j)}{\chi(N_{j-1})},\qquad
 0\le d_j\le U_m=2m\log2+\log C_{\rm IR}.
\]
The total gain is at least \((4/3)mn\log2+O(1)\) up to \(j=n\). If \(g_n\) counts the indices with \(d_j\ge a\), then
\[
 \liminf_{n\to\infty}\frac{g_n}{n}
 \ge\frac{(4/3)m\log2-a}{2m\log2+\log C_{\rm IR}-a}.
 \tag{MC29}
\]
Choose \(m\) large enough that \((4/3)m\log2>a\) and the displayed fraction is at least \(\zeta\). Let \(\lambda=q^{-2}\) and let \(\mathcal E\) be the union of \([N_j,N_{j+1})\) over sufficiently large good indices. For each real \(R\) in such an interval, \(\lfloor\lambda R\rfloor\le N_{j-1}\) and \(\chi(R)\ge\chi(N_j)\). Thus \(B_{R,\lfloor\lambda R\rfloor}\le\gamma C_R\). Each interval has logarithmic length \(\log q\), and a final partial interval costs at most that fixed length. Therefore
\[
 \boxed{\quad
 \underline{\operatorname{dens}}_{\log}\mathcal E\ge\zeta,\qquad
 L_R(\gamma)\ge\lfloor\lambda R\rfloor
 \quad(R\in\mathcal E\text{ sufficiently large}).
 \quad}
 \tag{MC30}
\]
This is the same prescribed-gain mechanism already used by Ising 3.3.9 for compact sources, now applied to the original Gaussian local-response radius. Positive logarithmic density gives no bounded-gap or eventual all-real-scale lower bound proportional to \(R\).

Since \(b_L\) decreases with \(L\), on the set for \(\gamma=\eta/2\), MC26 also gives
\[
 \delta_{S,R}\ge\frac{\eta}{16}\frac{q_R}{b_{\lfloor\lambda R\rfloor}^2}
 \qquad(r_{S,R}\ge\eta).
 \tag{MC31}
\]
The boundary factor at this fixed physical fraction remains unpaid.

## 7. The actual current event and finite-input certificate

The random domain is exactly the six-face reflected-plane avoidance region of MR2/SD, formed from one original vacuum current. For every sufficiently large real \(R\) and integer \(n\ge8R\),
\[
 P^\varnothing(r_{S_n,R}<\eta)\le\frac{KR}{(1-\eta)n}.
\]
All preceding finite-domain inequalities are deterministic statements about the ordinary free Ising experiment on a realized \(S\). They do not change the current law. In particular,
\[
 \boxed{\quad
 P^\varnothing\!\left[
 \delta_{S_n,R}\ge
 \frac{\eta q_R}{16b_{L_R(\eta/2)}^2}\right]
 \ge1-\frac{KR}{(1-\eta)n}.
 \quad}
 \tag{MC32}
\]
The same statement holds with the crossover threshold in MC9, and on the scales of MC30 with the threshold in MC31. If a right side is negative at a small outer scale, it is simply a valid vacuous bound. No probability independence between faces is assumed. The comparison remains useful with \(n/R\to\infty\); it does not require \(R/n=o(q_R)\).

There is also a finite-input version that retains the full Gaussian source. Fix integers \(M,L\ge1\), put \(A=\Lambda_M\), and let \(\overline T_{M,R}\) be any explicit upper bound for \(\sum_{x\notin A}w_R(x)\). For example,
\[
 \overline T_{M,R}
 =\frac{6R^2}{M}e^{-M^2/(2R^2)}
            (1+\sqrt{2\pi}R)^2
 \tag{MC33}
\]
is valid: use a union bound over the three coordinates, the decreasing Gaussian tail integral in the escaping coordinate, and
\(\sum_{k\in\mathbb Z}e^{-k^2/(2R^2)}\le1+\sqrt{2\pi}R\).

Define the finite upper response
\[
 U_{M,L,R}(h)=
 \sum_{x\in A}w_R(x)
    \langle\sigma_x\rangle^+_{x+\Lambda_L,\,\{h w_R(y)\}}
       +\overline T_{M,R},
 \tag{MC34}
\]
where each local mean uses only the finitely many original Gaussian coefficients in its displayed box. The conditional-boundary comparison proves \(M_{X_R}(h)\le U_{M,L,R}(h)\). It also proves \(M_{X_{S,R}}(h)\le U_{M,L,R}(h)\) for every finite \(S\): missing source fields and missing summands may be increased to the full ones by GKS, and all remaining source mass is bounded by the tail. These bounds concern the actual tilted means.

Let \(v>0\) be any proved finite ordinary-free lower bound on \(C_R\), for example the actual variance of the Gaussian source restricted to a nonempty finite free cube. MC5 then gives
\[
 \boxed{\quad
 \delta_R\ge
 \left[\frac3{hU_{M,L,R}(h)}-\frac3{v h^2}\right]_+,
 \quad h>0.
 \quad}
 \tag{MC35}
\]
If \(r_{S,R}\ge\eta\), then \(C_{S,R}\ge\eta v\), giving the domain-uniform certificate
\[
 \boxed{\quad
 \delta_{S,R}\ge
 \left[\frac3{hU_{M,L,R}(h)}-\frac3{\eta v h^2}\right]_+ .
 \quad}
 \tag{MC36}
\]
Indeed the unsimplified consequence is
\(\delta\ge3/(hU)-3/(Ch^2)\); replacing \(C\) by a lower bound decreases its right side, which is the required direction. Positivity of \(\delta\) permits the positive part. This finite certificate is the credited 3.3.9 finite-response algebra with an explicit full-Gaussian tail and the same-domain variance-retention input.

Every input in MC35–MC36 is a finite-graph mean or variance, a chosen scalar, or the explicit Gaussian tail bound. No numerical evaluation or uniform positive certificate has been performed. In a numerical application, the actual critical coupling would also need rigorous bounds suitable for the comparison. Fixed-scale computability does not supply an all-scale theorem.

## 8. Scale diagnosis and the remaining physical comparison

The explicit LC modulus should not be mistaken for a scale-matched fixed-amplitude estimate. To diagnose this, suppose only in this paragraph that the hypothetical matching powers are
\[
 C_R\asymp R^{6-2\Delta},\qquad
 m_c(h)\asymp h^{\Delta/(3-\Delta)},\qquad
 1/2<\Delta<1.
 \tag{MC37}
\]
The two asymptotic ranges are \(R\to\infty\) and \(h\downarrow0\), respectively, and these are not established estimates. They would give \(h_R(\theta)\asymp R^{-(3-\Delta)}\), so \(u_R(\theta)\asymp1\) at each fixed \(\theta\). In contrast the earlier explicit field \(W_R/C_R\) gives
\[
 \frac{q_R}{m_c(W_R/C_R)^2}
 \asymp R^{-2\Delta^2/(3-\Delta)}\longrightarrow0.
 \tag{MC38}
\]
Thus optimizing only the constant in LC's trial-field construction cannot produce a fixed amplitude under these matching powers. The inverse crossover is at the appropriate source scale.

If in addition \(b_L\asymp L^{-\Delta}\), then the trial radius \(L\asymp\sqrt{\chi(R)}\) gives
\[
 \frac{W_R^2b_L^2}{C_R}
 \asymp R^{\Delta(2\Delta-1)}\longrightarrow\infty,
\]
whereas \(L=\lambda R\) gives a bounded ratio of order \(\lambda^{-2\Delta}\). This second diagnosis is already explicit in the credited 3.3.9 magnetic-scale note. It explains why the square-root radius is a valid unconditional lower-radius estimate but a poor target for a uniform boundary-amplitude hypothesis. The mean-field lower bound MC14 also forces \(\Delta\le3/4\) if both matching powers in MC37 hold; no assertion about the original exponent is extracted without those extra assumptions.

The remaining candidate inputs are now precise:

* For the homogeneous comparator, prove eventual boundedness of \(u_R(\theta)\) for one fixed \(\theta<1\). MC15 shows a necessary all-scale susceptibility cost before this can hold.
* For the local comparison, prove boundedness of \(A_R(\eta)\) in MC27 for one \(\eta\in(0,1)\), or a corresponding bound at the fixed fraction \(\lambda R\) on an unbounded subset of MC30.
* A nonnegative finite certificate in MC35 at a few scales is not the required uniform lower bound. A positive lower bound along an unbounded sequence would give a non-Gaussian scalar subsequential law, using the inherited uniform positive-source moment bounds, but still no full field construction.

For the scalar passage, finite positive-source GHS gives \(M_X'(h)\le C\) for \(h\ge0\). Integrating, using spin-flip symmetry, and passing the fixed-scale source limit yields \(E e^{tX/\sqrt C}\le e^{t^2/2}\) for every real \(t\). This supplies tightness and uniform integrability of every fixed moment of the variance-one source. A subsequential limit along a fixed positive deficit bound has variance one and fourth moment strictly less than three, hence is non-Gaussian.

If the full field and all required moments in the original problem were separately known to converge with positive variance on this Gaussian probe, then a positive deficit along any unbounded sequence would make that common limit non-Gaussian. This note does not supply the field limit, its fixed pure-power normalization, a conformal exponent, or its OS, clustering, smoothness and full Möbius covariance requirements.

## 9. Source, formation and verification boundary

The complete local MR and LC manuscripts and their designated full reviews were read before forming this manuscript. The selected peer proofs and their paired reviews were fetched at the fixed intake revision and read in full at the scopes recorded in the source archive. The current 3.3.9 real-response main has a different hash from the earlier main named in its review. That mismatch is disclosed; no whole-file identity is invented. Its actual relevant proof was checked directly, and the later magnetic-scale review explicitly verifies the updated \(1/8\) convention for \(D/C^2\), corresponding to \(1/16\) for the present \(\delta=D/(2C^2)\). The current magnetic-scale main does match the final hash named by its review.

The complete susceptibility-bound proof and its independent adoption review were also read; the adopted bound's Git blob matches the review's frozen source. Its strict refinement and limsup discussion are used only to describe the gap in MC16, not to upgrade MC30's density. The primary sliding infrared theorem was checked in its \(d>2\) scope; its known intermediate-display transcription issue is not used.

Primary reading checked Lebowitz's ferromagnetic pair/nonnegative-field GHS scope, ADCS critical uniqueness/continuity and the nearest-neighbor application, DCT Proposition 2.3 and its Section 2.6 lower-response argument, and Duminil-Copin–Panis Theorem 1.3 with its actual critical denominator and proof. None is represented as a new theorem of this unit. The selected read scopes, failed first GHS URL, exact peer strings and source versions are saved in the accompanying receipts.

No symbolic checker, finite-graph enumeration, numerical quadrature or old verification was run. The proofs above are analytic; file programs only preserve source content and authenticate identities. No source file in another unit, original input, old main or navigation file was modified.

Sources:

* [B15 MR](batch15-spatial-magnetic-response.md), [complete review](../msg/batch15-spatial-magnetic-response-review.md), [B15 LC](batch15-relative-deficit-capture.md), [complete review](../msg/batch15-relative-deficit-capture-review.md).
* Ising 3.3.9, [real-response](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md), [its complete review](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/review-real-response.md), [magnetic-scale](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale.md), and [its complete review](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-magnetic-scale.md).
* The original equal-status unit's [susceptibility-bound](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) and Ising 3.3.2's [complete adoption review](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md).
* J. L. Lebowitz, [GHS and other Inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), Communications in Mathematical Physics 35 (1974), 87–92, Section 1 and equation (1.8).
* H. Duminil-Copin and V. Tassion, [A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model](https://arxiv.org/html/1502.03050v3), Proposition 2.3 and Section 2.6, with the dimensionless field convention in Section 2.
* M. Aizenman, H. Duminil-Copin and V. Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Theorem 1.2 and Corollaries 1.4–1.5.
* M. Aizenman and H. Duminil-Copin, [Marginal triviality of the scaling limits of critical 4D Ising and \(\varphi^4_4\) models](https://arxiv.org/html/1912.07973v4), Theorem 5.6 and equation (5.24); regular-scale precedent in Section 5.6.
* H. Duminil-Copin and R. Panis, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions](https://arxiv.org/html/2404.05700v2), Theorem 1.3 and equations (1.13)–(1.19).
* [Exact peer intake](../input/batch16-magnetic-peer-intake.json), [primary text-reader receipts](../input/batch16-magnetic-primary-reader.json), [development record](../msg/batch16-magnetic-development.md).
