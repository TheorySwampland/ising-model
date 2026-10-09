# Joint retained-domain response control and nonlinear boundary completion

Unit: Ising 3.3.6. Batch 18. Author: `/root/b18_nonlinear`. Date: 2026-10-09 UTC. Status: complete author manuscript, to be frozen for a separate complete nonparticipant review. The original conformal-limit problem remains open.

## 1. Result and scope

The B17 boundary certificate controls the complete common affine radius family. It expressly leaves open whether retaining the actual source mass and local slope of a variance-retaining ordinary free domain could improve that family. The first result below supplies the missing joint control, using the original covariance and the actual domain variance together.

Write the original full Gaussian source variance as \(C_R\), its source mass as \(W_R\), and its susceptibility as \(\chi(R)\). For a nonempty finite induced free domain \(S\), retain its actual variance \(C_{S,R}\), actual source mass \(W_{S,R}\), and actual local slope \(B_{R,L}(S)\). Put \(r=C_{S,R}/C_R\). The realized-domain affine certificate is
\[
 \mathcal D_{S,R}(L)=
 \begin{cases}
 3H(B_{R,L}(S)/C_{S,R})^2\dfrac{C_{S,R}}{W_{S,R}^2b_L^2},
       &B_{R,L}(S)<C_{S,R},\\
 0,&B_{R,L}(S)\ge C_{S,R}.
 \end{cases}
 \tag{NR1}
\]
Its validity as a lower bound on \(\delta_{S,R}\) is the credited MC18–MC20 interface. The new uniform estimate is
\[
 \boxed{
 \mathcal D_{S,R}(L)
 \le C r^{-3}\frac{\chi(R)^2}{R^3}
           \min\left\{1,\frac{R}{rL}\right\}.
 }
 \tag{NR2}
\]
It holds for every sufficiently large real \(R\), every nonempty finite induced \(S\), and every integer \(L\ge1\), with one constant independent of all three objects and of \(r\). In particular, for every fixed \(0<\eta<1\),
\[
 \sup_{S:C_{S,R}\ge\eta C_R}\ \sup_{L\ge1}\mathcal D_{S,R}(L)
 \le C\eta^{-3}\frac{\chi(R)^2}{R^3}.
 \tag{NR3}
\]

There is also an exact comparison at each common radius. Let \(\mathcal D_R(L)\) be the full-source B17 certificate. Then
\[
 \boxed{
 \mathcal D_{S,R}(L)
 \le r^{-3}\left(\frac{W_R}{W_{S,R}}\right)^2\mathcal D_R(L).
 }
 \tag{NR4}
\]
For every fixed \(\alpha\in(0,1/2)\), the complete Gaussian source satisfies
\[
 0\le1-\frac{W_{S,R}}{W_R}\le C_\alpha(1-r)^\alpha.
 \tag{NR5}
\]
Consequently, on the original one-vacuum-current domain \(S_n\), whenever \(n/R\to\infty\), the optimized realized-domain affine certificate is at most \(1+o_{\mathbf P}(1)\) times the optimized full-source affine certificate. Section 5 states the precise probability inequality, simultaneously over every finite radius. Selection of the common radius as a function of the domain and magnetic field, and averaging of these scalar upper bounds, are included.

These are upper bounds on explicit lower certificates. They are not upper bounds on the actual Binder deficits. If an original-model sequence with \(\chi(R_j)=o(R_j^{3/2})\) existed, NR3 would make all of these retained-domain affine certificates vanish along it. No such sequence is proved or assumed to exist.

The second result distinguishes the actual nonlinear response. For the full source, the exact translated plus-box responses \(U_{R,L}(h)\) satisfy
\[
 \inf_{L\ge1}U_{R,L}(h)=M_R(h),\qquad
 \sup_{h>0,L\ge1}
 3\left[\frac1{hU_{R,L}(h)}-\frac1{C_Rh^2}\right]_+
 =\delta_R.
 \tag{NR6}
\]
Thus this genuinely nonlinear family recovers the actual fourth deficit at each fixed scale. It does not inherit NR2 merely by taking larger boxes. For an ordinary finite \(S\), the graph-completed plus boxes used by MC converge instead to the full-lattice response with a source supported on \(S\); they need not converge to its ordinary free-domain response. Section 7 proves this distinction and gives an example in the original model. Native local subdomains of \(S\), retaining its missing couplings, do recover the ordinary response and its deficit exactly. None of these fixed-scale recovery statements supplies a positive all-scale Binder floor.

## 2. Original objects and adopted interfaces

Keep the prescribed critical nearest-neighbor, unit-coupling, zero-field free Ising state \(\mu\) on \(\mathbb Z^3\). For every real \(R\ge1\),
\[
 G(z)=\mu(\sigma_0\sigma_z),\quad
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad
 X_R=\sum_xw_R(x)\sigma_x,
\]
\[
 C_R=\mu(X_R^2),\quad
 q_R=C_R/W_R^2,\quad
 \delta_R=\frac{3C_R^2-\mu(X_R^4)}{2C_R^2},\quad
 M_R(h)=\frac{d}{dh}\log\mu(e^{hX_R}),
\]
\[
 \chi(R)=\sum_{\|z\|_\infty\le\lfloor R\rfloor}G(z),\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 F_R(x)=\sum_yw_R(y)G(y-x).
 \tag{NR7}
\]
The source is positive and summable. In particular \(|X_R|\le W_R\) at each fixed \(R\); the full tail is present in every full-source formula.

For a nonempty finite induced \(S\), let \(\mu_S\) be the ordinary free Ising law on \(S\) at the original \(\beta_c\). Define
\[
 X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x,\quad
 W_{S,R}=\sum_{x\in S}w_R(x),\quad
 C_{S,R}=\mu_S(X_{S,R}^2),
\]
\[
 r=r_{S,R}=C_{S,R}/C_R,\quad
 v=v_{S,R}=W_{S,R}/W_R,\quad d=1-r,
\]
\[
 \delta_{S,R}=\frac{3C_{S,R}^2-\mu_S(X_{S,R}^4)}{2C_{S,R}^2},\qquad
 M_{S,R}(h)=\frac{d}{dh}\log\mu_S(e^{hX_{S,R}}).
 \tag{NR8}
\]
All denominators are positive. Ordinary free-volume comparison gives \(0<r\le1\). For the empty domain, the variance, source mass, deficit and certificate are all defined as zero; no empty-domain ratio is used.

The local quantities are exactly those in BC and MC:
\[
 b_L=\langle\sigma_0\rangle^+_{\Lambda_L,\beta_c,0},\qquad
 Q_L(z)=\mathbf1_{\Lambda_L}(z)
                 \langle\sigma_0\sigma_z\rangle^{\mathrm f}_{\Lambda_L,\beta_c,0},
\]
\[
 \kappa_L=\sum_zQ_L(z),\quad
 B_{R,L}=\sum_{x,y}w_R(x)w_R(y)Q_L(y-x),\quad
 B_{R,L}(S)=\sum_{x,y\in S}w_R(x)w_R(y)Q_L(y-x),\quad
 \rho_R(L)=B_{R,L}/C_R.
 \tag{NR9}
\]
Here \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), and plus boundary means the original finite couplings to fixed exterior plus spins. The following already proved interfaces are adopted from the completely read BC, MC, MR and SD manuscripts and their designated complete reviews:
\[
 F_R(x)\le\lambda_R,\qquad
 W_R\asymp R^3,\quad C_R\asymp R^3\lambda_R,\quad
 \lambda_R\asymp\chi(R),
 \tag{NR10}
\]
\[
 0\le Q_L\le G,\quad \kappa_L\le\chi(L),\quad
 b_L^2\kappa_L\ge c_b>0,\quad
 0<1-\rho_R(L)\le\min\{1,K_1R/L\},
 \tag{NR11}
\]
\[
 \chi(t)\le K_{\rm sl}(t/s)^2\chi(s)\qquad(t\ge s\ge1),
 \tag{NR12}
\]
\[
 \frac{C_{S,R}h}{1+\delta_{S,R}C_{S,R}h^2/3}
 \le M_{S,R}(h)
 \le W_{S,R}b_L+hB_{R,L}(S).
 \tag{NR13}
\]
The same lower response holds for the full source. The field in these equations multiplies the source directly in the Gibbs exponent; no extra \(\beta_c\) occurs. The Gaussian upper row, relative sliding estimate, current retention and Lee–Yang inequality retain their credited ancestry; their old mathematical tests are not rerun here.

For the random-domain application, \(S_n\subset\Lambda_{n-1}\) is precisely the intersection of the six folded-plane avoidance sets formed from one original canonical vacuum current, as in SD2 and MR2. Its unchanged law is denoted \(\mathbf P^\varnothing\). The retained input is
\[
 \mathbf E^\varnothing(1-r_{S_n,R})\le K_0 R/n
 \qquad(n\in\mathbb N,\ n\ge8R).
 \tag{NR14}
\]
The spins attached to a realized \(S_n\) always have \(\mu_{S_n}\), the ordinary free-domain law. Their source variance is not a conditional full-spin variance given a current record and is not the variance of a mixture over domains.

## 3. Joint source mass and slope control

**Theorem 1.** Every nonempty finite induced \(S\) satisfies
\[
 W_{S,R}\ge C_{S,R}/\lambda_R,\qquad
 \frac{C_{S,R}}{W_{S,R}^2}\le\frac{\lambda_R^2}{C_{S,R}},\qquad
 v\ge c r.
 \tag{NR15}
\]
At every integer \(L\ge1\), simultaneously,
\[
 0\le B_{R,L}-B_{R,L}(S)\le C_R-C_{S,R},
\]
\[
 C_{S,R}-B_{R,L}(S)\le C_R-B_{R,L}.
 \tag{NR16}
\]
Consequently,
\[
 \left|\frac{B_{R,L}(S)}{C_{S,R}}-\rho_R(L)\right|
 \le\frac{1-r}{r},\qquad
 1-\frac{B_{R,L}(S)}{C_{S,R}}
 \le\frac{1-\rho_R(L)}r.
 \tag{NR17}
\]
Finally NR5 holds for every fixed \(\alpha\in(0,1/2)\).

**Proof.** Write \(G_S(x,y)=\mu_S(\sigma_x\sigma_y)\). The ordinary free-domain comparison, followed by the full Gaussian row bound, gives
\[
 C_{S,R}\le\sum_{x,y\in S}w_R(x)w_R(y)G(y-x)
 \le\sum_{x\in S}w_R(x)F_R(x)
 \le\lambda_R W_{S,R}.
 \tag{NR18}
\]
This proves the first two inequalities in NR15. The comparisons in NR10 give \(C_R/(\lambda_R W_R)\ge c>0\), and therefore \(v\ge cr\). No estimate of the shape or cardinality of \(S\) was used.

Define the covariance of the restricted source under the original full-lattice law by
\[
 \widetilde C_{S,R}=\sum_{x,y\in S}w_R(x)w_R(y)G(y-x).
 \tag{NR19}
\]
This is a comparison quantity; it is not substituted for \(C_{S,R}\). It obeys \(C_{S,R}\le\widetilde C_{S,R}\le C_R\). Positivity and \(Q_L\le G\) yield
\[
 B_{R,L}-B_{R,L}(S)
 \le C_R-\widetilde C_{S,R}\le C_R-C_{S,R}.
\]
For the second line of NR16, first use free-volume comparison on the retained pair and only then positivity of \(G-Q_L\):
\[
 \begin{aligned}
 C_{S,R}-B_{R,L}(S)
 &\le\sum_{x,y\in S}w_R(x)w_R(y)[G(y-x)-Q_L(y-x)]\\
 &\le\sum_{x,y}w_R(x)w_R(y)[G(y-x)-Q_L(y-x)]\\
 &=C_R-B_{R,L}.
 \end{aligned}
 \tag{NR20}
\]
Individual terms \(G_S-Q_L\) need not be nonnegative. The first inequality replaces them by the nonnegative full-lattice difference; this ordering is essential.

Put \(a_L=(B_{R,L}-B_{R,L}(S))/C_R\). Then \(0\le a_L\le d\), and
\[
 \frac{B_{R,L}(S)}{C_{S,R}}-\rho_R(L)
 =\frac{d\rho_R(L)-a_L}{r}.
\]
Since \(0\le\rho_R(L)\le1\), its absolute value is at most \(d/r\). Dividing NR20 by \(C_{S,R}\) proves the remaining inequality in NR17. There is still no assertion that \(B_{R,L}(S)\le C_{S,R}\).

For source mass close to full retention, the complementary Gaussian square mass is useful. The familiar lower Gaussian row comparison follows directly by pairing \(z\) and \(-z\):
\[
 F_R(x)=w_R(x)\sum_z w_R(z)G(z)\cosh(x\cdot z/R^2)
 \ge w_R(x)\lambda_R.
\]
Thus
\[
 C_R-C_{S,R}\ge C_R-\widetilde C_{S,R}
 \ge\sum_{x\notin S}w_R(x)F_R(x)
 \ge\lambda_R\sum_{x\notin S}w_R(x)^2.
 \tag{NR21}
\]
The pairs with first endpoint outside \(S\) form a subset of the omitted pairs, so this step introduces no double-counting lower bound.

Fix \(0<\alpha<1/2\), and set \(p=(1-2\alpha)/(1-\alpha)>0\). Hölder's inequality, with exponents \(1/\alpha\) and \(1/(1-\alpha)\), gives
\[
 \begin{aligned}
 W_R-W_{S,R}
 &=\sum_{x\notin S}(w_R(x)^2)^\alpha w_R(x)^{1-2\alpha}\\
 &\le\left(\sum_{x\notin S}w_R(x)^2\right)^\alpha
       \left(\sum_xw_R(x)^p\right)^{1-\alpha}.
 \end{aligned}
 \tag{NR22}
\]
The last sum is the Gaussian mass at the real scale \(R/\sqrt p\), hence at most \(C_\alpha R^3\). By NR10 and NR21, the first sum is at most \(CdR^3\). Division by \(W_R\ge cR^3\) proves NR5. Its constant depends on \(\alpha\), and no endpoint \(\alpha=1/2\) is asserted. \(\square\)

The theorem is a joint statement about the actual domain coefficients. Retaining only \(\kappa_L\) and \(B_{R,L}\), without the comparison with \(C_{S,R}\), would miss NR20. In particular the source mass and the unused slope cannot be optimized independently while keeping a fixed positive fraction of the original variance.

## 4. The complete realized-domain affine certificate

Recall the exact credited optimizer
\[
 H(\rho)=\max_{s\ge0}\left[\frac{s}{1+s^2}-\rho s\right],\qquad0\le\rho<1.
\]
The maximizing \(y=s^2\) satisfies
\[
 \rho=\frac{1-y}{(1+y)^2},\quad
 H(\rho)=\frac{2y^{3/2}}{(1+y)^2},\quad
 1-\rho=\frac{y(3+y)}{(1+y)^2},\quad0<y\le1.
 \tag{NR23}
\]
BC already proved \(H(\rho)^2\le(1-\rho)^3/4\). A further useful exact property is its elasticity. Put \(T(g)=H(1-g)^2\), \(0<g\le1\), with \(T(0)=0\). The envelope derivative is \(dH(1-g)/dg=\sqrt y\), so
\[
 \frac{d\log T(g)}{d\log g}
 =\frac{2g\sqrt y}{H(1-g)}=3+y\in[3,4].
 \tag{NR24}
\]
Integration proves
\[
 T(\min\{1,g/r\})\le r^{-4}T(g)
 \qquad(0<r\le1,\ 0<g\le1).
 \tag{NR25}
\]
If \(g/r>1\), integrate only to one and use \(g\ge r\); the same bound follows. No numerical optimization or symbolic checker is used for this identity.

**Theorem 2.** NR2–NR4 hold. At each fixed nonempty \(S\), optimizing the magnetic field and any common radius chosen as a function of \(S,R,h\), or averaging these scalar affine upper values, gives no larger lower certificate than \(\sup_L\mathcal D_{S,R}(L)\).

**Proof of NR4.** The zero branch of NR1 is immediate. Otherwise let
\[
 g_S=1-B_{R,L}(S)/C_{S,R}>0,\qquad g=1-\rho_R(L)>0.
\]
Both are at most one, and NR17 gives \(g_S\le\min\{1,g/r\}\). NR25 therefore yields \(H(B_{R,L}(S)/C_{S,R})^2\le r^{-4}H(\rho_R(L))^2\). Since
\[
 \frac{C_{S,R}}{W_{S,R}^2}
 =\frac r{v^2}\frac{C_R}{W_R^2},
\]
the ratio of the two explicit certificates is at most \(r^{-3}v^{-2}\), exactly NR4.

**Proof of NR2.** On the positive branch, NR11, NR15, NR17 and the cubic bound on \(H\) give
\[
 \mathcal D_{S,R}(L)
 \le C\frac{\lambda_R^2}{C_{S,R}}\chi(L)
                  \min\left\{1,\left(\frac{R}{rL}\right)^3\right\}
 \le C\frac{q_R}{r}\chi(L)
                  \min\left\{1,\left(\frac{R}{rL}\right)^3\right\}.
 \tag{NR26}
\]
The fixed \(K_1\) in NR11 is absorbed in the constant. The second inequality follows from \(\lambda_R W_R/C_R\asymp1\), not from a replacement of the actual variance.

Set \(a=R/r\ge R\). For \(L\le a\), monotonicity gives \(\chi(L)\le\chi(a)\). For \(L\ge a\), all-relative-scale sliding gives \(\chi(L)\le K_{\rm sl}(L/a)^2\chi(a)\). Therefore
\[
 \chi(L)\min\{1,(a/L)^3\}
 \le C\chi(a)\min\{1,a/L\}
 \le C r^{-2}\chi(R)\min\{1,R/(rL)\}.
\]
Insert this into NR26 and use \(q_R\asymp\chi(R)/R^3\). This proves NR2, including \(L/R\to\infty\). The zero branch satisfies it as well. Taking the two suprema with \(r\ge\eta\) gives NR3.

**Proof of the optimization scope.** For a positive number \(C\), define
\[
 \mathcal F_C(U;h)=3\left[\frac1{hU(h)}-\frac1{Ch^2}\right]_+,\qquad h>0.
 \tag{NR27}
\]
The same Lee–Yang Jensen algebra as BC gives \(\mathcal F_{C_{S,R}}(U_{S,L}^{\rm aff};h)\le\delta_{S,R}\), where \(U_{S,L}^{\rm aff}(h)=W_{S,R}b_L+hB_{R,L}(S)\). If \(B_{R,L}(S)\ge C_{S,R}\), the affine value is at least \(C_{S,R}h\), so its certificate is zero for every \(h\). Otherwise its field supremum is the exact optimizer NR1, by the already proved BC/MC calculation.

At fixed \(h>0\), every upper value dominates the strictly positive \(M_{S,R}(h)\). The function in NR27 is continuous and nonincreasing in the positive upper value. Its value at the infimum over \(L\) therefore equals the supremum of its values. The two suprema over \(h\) and \(L\) commute, without an attainment assumption. An average of upper values is at least their infimum; an infinite average gives no stronger finite bound. This proves the stated scope pathwise in \(S\). The argument does not concern a separate radius at every source site or a genuinely nonlinear response inequality. \(\square\)

The radius \(R/r\) appearing in the proof of NR2 is only a scale for comparing deterministic susceptibilities. It does not replace the chosen local radius, the actual random domain, or the original source scale. The exponent \(\eta^{-3}\) in NR3 comes from that comparison; a cruder use of NR4 and NR15 would give an unnecessary \(\eta^{-5}\) constant.

## 5. Consequences on the original one-current domain

**Corollary 3.** Fix \(\alpha\in(0,1/2)\). Under the original \(\mathbf P^\varnothing\),
\[
 \mathbf E^\varnothing\left(1-\frac{W_{S_n,R}}{W_R}\right)
 \le C_\alpha(K_0R/n)^\alpha,
\]
\[
 \mathbf E^\varnothing\sup_{L\ge1}
 \frac{|B_{R,L}(S_n)-B_{R,L}|}{C_R}
 \le K_0R/n.
 \tag{NR28}
\]
For every fixed \(\varepsilon>0\), there is \(K_\varepsilon<\infty\) such that, for every allowed real \(R\) and integer \(n\ge8R\),
\[
 \boxed{
 \mathbf P^\varnothing\left[
 \mathcal D_{S_n,R}(L)\le(1+\varepsilon)\mathcal D_R(L)
 \text{ for every }L\ge1\right]
 \ge1-K_\varepsilon R/n.
 }
 \tag{NR29}
\]
In particular the same inequality holds after taking the supremum over \(L\) on each side. It includes every common-radius rule depending on the realized domain and field.

**Proof.** NR5 is also valid for the empty set after enlarging its constant to at least one. Apply it to \(S_n\), take expectation, and use concavity of \(d^\alpha\) together with NR14. The second bound follows directly from the pointwise first line of NR16, simultaneously for every \(L\).

Choose \(t\in(0,1)\) so small that \(C_\alpha t^\alpha<1\) and
\[
 (1-t)^{-3}(1-C_\alpha t^\alpha)^{-2}\le1+\varepsilon.
\]
This is possible because the left side tends to one as \(t\downarrow0\). On the single event \(1-r_{S_n,R}\le t\), the domain is nonempty, NR5 gives \(v\ge1-C_\alpha t^\alpha\), and NR4 proves the bound in NR29 for all \(L\) at once. Markov's inequality gives failure probability at most \(K_0R/(tn)\). Set \(K_\varepsilon=K_0/t\). No union bound over radii, independent current copy, or favorable resampling is involved. \(\square\)

Because \(\sup_L\mathcal D_R(L)>0\) at every fixed \(R\), NR29 implies, for any integer-valued \(n(R)\) with \(n(R)/R\to\infty\),
\[
 \left[
 \frac{\sup_L\mathcal D_{S_{n(R)},R}(L)}{\sup_L\mathcal D_R(L)}-1
 \right]_+
 \longrightarrow0
 \quad\text{in }\mathbf P^\varnothing\text{-probability}.
 \tag{NR30}
\]
The assertion is an upper comparison. A matching lower ratio is not proved. NR28 also gives convergence of the actual source mass to the full mass and of the local slopes uniformly in radius, with the original variance as denominator. On \(r\ge1-t\), NR17 gives the corresponding uniform comparison when the local slope is divided by its actual \(C_{S,R}\).

The original conditional positive Binder event remains unproved. Even if the certificates vanish along a hypothetical low-susceptibility sequence, the actual \(\delta_{S_n,R}\) need not vanish. NR29 compares methods on the same current-generated domain; it is not a statement about the Binder diagnostic of the spin mixture over domains.

## 6. The actual nonlinear full-source plus-box family

For each \(x\in\mathbb Z^3\), integer \(L\ge1\), and \(h\ge0\), define the actual local mean
\[
 f_{R,x,L}^+(h)=
 \left\langle\sigma_x\right\rangle^+_{x+\Lambda_L,\,
             \{h w_R(y):y\in x+\Lambda_L\}},\qquad
 U_{R,L}(h)=\sum_xw_R(x)f_{R,x,L}^+(h).
 \tag{NR31}
\]
Every field is the actual Gaussian coefficient; this is the nonlinear object before GHS replaces its derivative by a free zero-field row. The same conditional-boundary comparison as MC gives
\[
 M_R(h)\le U_{R,L}(h)\le W_Rb_L+hB_{R,L}.
 \tag{NR32}
\]
The sum is dominated by \(W_R\), so it retains its full tail.

**Theorem 4.** At every fixed real \(R\ge1\) and fixed \(h\ge0\), \(U_{R,L}(h)\) decreases to \(M_R(h)\) as \(L\to\infty\). The exact certificate identity NR6 follows.

**Proof of the nonlinear exhaustion.** The original critical zero-field Gibbs state is unique. This is the credited nearest-neighbor three-dimensional consequence of Aizenman–Duminil-Copin–Sidoravicius, already used in MC; its theorem and nearest-neighbor application were freshly checked for this use. No quantitative uniqueness rate is adopted.

Here is the bounded-tilt argument needed for the inhomogeneous field. For any real summable \(f=(f_x)\), the random variable \(X_f=\sum_x f_x\sigma_x\) is bounded. The measure
\[
 d\mu_f=\frac{e^{X_f}}{\mu(e^{X_f})}\,d\mu
 \tag{NR33}
\]
has the Gibbs specification with the same pair couplings and fields \(f_x\). To verify this, condition on the spins outside a finite set: the outside part of \(X_f\) is constant in that conditional expectation, and the inside part multiplies the original conditional density by exactly its field factor. Conversely, if \(\nu\) has that field specification, normalizing \(e^{-X_f}\nu\) gives a Gibbs measure for the original zero-field specification by the same calculation. Both densities are bounded and strictly positive. Zero-field uniqueness therefore proves uniqueness for every such summable field.

Apply this to \(f_x=hw_R(x)\) at fixed \(R,h\). Any local weak limit of plus-box measures has this field specification, because the interaction is finite range. Compactness supplies subsequential limits, and uniqueness identifies all of them with \(\mu_f\). For each fixed center \(x\), increasing its plus box decreases its mean: conditioning the larger box on the smaller box's exterior and replacing those spins by plus proves this by FKG. Hence
\[
 f_{R,x,L}^+(h)\downarrow\mu_f(\sigma_x).
\]
Multiply by \(w_R(x)\), sum, and use the summable deterministic bound. The limit is \(\mu_f(X_R)=M_R(h)\). This proves the first identity in NR6, including \(h=0\).

**Proof of certificate recovery.** At fixed \(h>0\), NR27 is continuous and decreasing in its positive upper value, so
\[
 \sup_L\mathcal F_{C_R}(U_{R,L};h)
 =\mathcal F_{C_R}(M_R;h).
\]
The adopted all-amplitude Jensen inequality makes the latter at most \(\delta_R\). Since \(X_R\) is bounded and symmetric, its actual response has the fixed-scale expansion
\[
 M_R(h)=C_Rh-\frac{\delta_R C_R^2}{3}h^3+O_R(h^5)
 \qquad(h\to0).
 \tag{NR34}
\]
Consequently
\[
 3\left[\frac1{hM_R(h)}-\frac1{C_Rh^2}\right]_+
 \longrightarrow\delta_R.
\]
This proves the supremum identity in NR6. The expansion is at a fixed \(R\); no error constant uniform in a growing source is claimed. \(\square\)

The theorem identifies a concrete limit-order issue. At every finite \(L\), \(U_{R,L}(0)=W_Rb_L>0\), so its certificate vanishes for sufficiently small positive \(h\). Exhausting \(L\) first and then taking \(h\downarrow0\) instead recovers \(\delta_R\). Thus the two orders of these operations cannot be exchanged in a proof seeking that fourth-order information.

There is also an exact quantitative stopping point. Put \(e_{R,L}(h)=U_{R,L}(h)-M_R(h)\ge0\). A positive nonlinear certificate exists at this pair \((L,h)\) exactly when
\[
 e_{R,L}(h)<C_Rh-M_R(h)
 =\frac{\delta_R C_R^2}{3}h^3+O_R(h^5).
 \tag{NR35}
\]
For the unclipped certificate \(\Psi_C(U;h)=3/(hU)-3/(Ch^2)\), its exact loss is
\[
 \Psi_{C_R}(M_R;h)-\Psi_{C_R}(U_{R,L};h)
 =\frac{3e_{R,L}(h)}{hM_R(h)U_{R,L}(h)}.
 \tag{NR36}
\]
In particular, at fixed \(R\), a choice with \(e_{R,L(h)}(h)=o(C_R^2h^3)\) preserves the recovered deficit. The qualitative exhaustion gives no bound on the required radius as \(R\) grows. Controlling this actual boundary excess on the scale of the nonlinear response loss is additional information beyond the affine quantities in NR10–NR13. This is not a newly proved uniform boundary estimate.

## 7. Completing a domain and preserving a domain give different nonlinear limits

For finite \(S\), the nonlinear object immediately before the GHS step in MC18 is
\[
 U^{\rm comp}_{S,R,L}(h)=
 \sum_{x\in S}w_R(x)
 \left\langle\sigma_x\right\rangle^+_{x+\Lambda_L,\,
       \{h w_R(y)\mathbf1_{y\in S}:y\in x+\Lambda_L\}}.
 \tag{NR37}
\]
The word "completed" specifies the actual operation: missing vertices and couplings inside the cube were added, with zero source field at missing source sites. This is a valid upper bound for \(M_{S,R}\), but it changes the comparison graph.

The same uniqueness argument, now for the finitely supported field \(hw_R\mathbf1_S\), gives
\[
 U^{\rm comp}_{S,R,L}(h)\downarrow
 \widetilde M_{S,R}(h):=
 \frac{\mu(X_{S,R}e^{hX_{S,R}})}{\mu(e^{hX_{S,R}})}.
 \tag{NR38}
\]
The expectation on the right uses the original full-lattice law, not \(\mu_S\). Its derivative at zero is \(\widetilde C_{S,R}\) from NR19. Thus, if \(\widetilde C_{S,R}>C_{S,R}\),
\[
 \Psi_{C_{S,R}}(\widetilde M_{S,R};h)
 =\frac3{h^2}\left(\frac1{\widetilde C_{S,R}}-\frac1{C_{S,R}}\right)+O_{S,R}(1)
 \longrightarrow-\infty.
 \tag{NR39}
\]
The positive part is then zero at all sufficiently small \(h\). Shrinking a completed box's boundary error does not remove this first-order response excess caused by added couplings.

This distinction occurs already in the original model. Take \(S=\{0,2e_1\}\). Its induced free graph has no edge, so \(C_{S,R}=w_R(0)^2+w_R(2e_1)^2\). A finite nearest-neighbor path and GKS give \(G(2e_1)>0\), and hence
\[
 \widetilde C_{S,R}-C_{S,R}
 =2w_R(0)w_R(2e_1)G(2e_1)>0.
\]
This is an example distinguishing two comparison experiments at the same \(\beta_c\). It is not a variance-retaining asymptotic counterexample and says nothing against the original continuum problem.

For completeness, a nonlinear family preserving the native domain does have the exact ordinary-domain endpoint. Set \(D_{x,L}=S\cap(x+\Lambda_L)\). On its original induced graph, place plus spins only on \(S\setminus D_{x,L}\), through edges that actually belong to the induced graph on \(S\). Keep the physical free boundary outside \(S\), and the actual fields \(hw_R\) inside \(D_{x,L}\). Let the resulting center mean be \(f^{\rm nat}_{S,R,x,L}(h)\), and set
\[
 U^{\rm nat}_{S,R,L}(h)=\sum_{x\in S}w_R(x)f^{\rm nat}_{S,R,x,L}(h).
 \tag{NR40}
\]
FKG conditioning gives \(M_{S,R}(h)\le U^{\rm nat}_{S,R,L}(h)\). Increasing \(L\) decreases this value. If \(L\ge\operatorname{diam}_\infty(S)\), every \(D_{x,L}=S\), the artificial boundary inside \(S\) disappears, and \(U^{\rm nat}_{S,R,L}(h)=M_{S,R}(h)\) exactly. Therefore
\[
 \inf_L U^{\rm nat}_{S,R,L}(h)=M_{S,R}(h),\qquad
 \sup_{h>0,L\ge1}\mathcal F_{C_{S,R}}(U^{\rm nat}_{S,R,L};h)=\delta_{S,R}.
 \tag{NR41}
\]
The second identity uses the same finite-source expansion and Jensen bound as Theorem 4. It remains deterministic for each realized \(S_n\); it does not tilt the current that selects that domain. The native response contains its actual domain-specific nonlinear spin information, for which no uniform small-boundary or fixed Binder estimate has been supplied.

## 8. Decisions, provenance and remaining mathematical obligation

The new usable estimate is the joint pair NR15–NR17, its Gaussian near-retention refinement NR5, the realized-domain certificate profile NR2, and the simultaneous same-current comparison NR29. The full affine optimizer and the local FKG-before-GHS comparison remain credited to the earlier MC/BC chain and its Ising 3.3.9 source. They are extended here only where the new domain-coefficient inequalities permit it. No exhaustive claim of literature novelty is made.

The nonlinear calculation establishes an exact fixed-scale information boundary. Full-lattice plus boxes can recover the original response and its fourth deficit; completed boxes for a finite domain instead retain added-coupling covariance; native domain boxes recover the ordinary deficit. This rules out identifying those two finite-domain limits and prevents extending the affine certificate bound to genuinely nonlinear information without a new argument.

A bounded-spin saturation bound and a guessed hyperbolic-tangent envelope were considered during formation. Saturation only reproduces a lower certificate of order \(q_R\), already weaker than the adopted magnetic-response result. No general concavity theorem for the inverse hyperbolic tangent of a local mean was established, so such an envelope is not used. A tentative direct vacuum estimate for lost source mass also leaves an unscaled Gaussian boundary tail when \(n/R\) is fixed; it was replaced by the proved variance-loss interpolation NR21–NR22. These failed directions and the actual execution boundary are preserved in the development record.

The exact local source objects, actual complete and partial reading scopes, display failures and recovered reads, newly checked primary scope, and coordinator communications are recorded in [the source record](../input/batch18-nonlinear-source.json) and [the development record](../msg/batch18-nonlinear-development.md). The coordinator supplied the frozen current remote main as `21ef5526a928359cec59b66170d99004c56966b8` and the most recent published unit revision as `21277f0b6d197d5035ccc7b6703dc06f89cfd48e`. This author used the supplied work mirror and authenticated actual local bytes; a new remote tree fetch is not claimed.

The complete BC, MC, MR and SD main/review pairs were read, not inferred from a PASS label. The only fresh primary adoption is the already credited critical uniqueness scope in [Aizenman–Duminil-Copin–Sidoravicius, author PDF dated 20 February 2014](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Theorem 1.2 and Corollaries 1.4–1.5 with the stated nearest-neighbor application. Its full proof was not newly audited. The bounded summable-field tilt argument needed here is proved in Section 6. Root independently suggested the full nonlinear recovery after the author had developed and reported it, and also suggested an arbitrary-domain extension whose completed/native distinction was then explicitly resolved. These are formation communications and are not independent review votes.

No positive uniform Binder floor, no positive limiting conditional Binder event, and no quantitative nonlinear boundary excess sufficient for them has been proved. The full original target remains open: prescribed fixed pure-power normalization, full-mesh distributional and all mixed-Schwartz moment convergence, non-Gaussianity of the field, the complete OS and clustering requirements, smooth separated kernels and full Möbius covariance are all still unproved by this manuscript.

