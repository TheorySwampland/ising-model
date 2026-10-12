# Complete disagreement reveal, its residual, and source-pair separation

Ising **3.3.7**, batch **015**, 2026-10-12 UTC. Author: `audit_geometry`.
**Author manuscript v2; independent review pending. The complete original problem remains OPEN.**

## 1. Scope and inherited input

This note continues [conditional-cumulant](conditional-cumulant.md), abbreviated CC. It proves an exact infinite reveal decomposition with a nonnegative residual, gives a sufficient random-domain boundary criterion for that residual to vanish, and localizes the positive response away from pairs of nearby bulk source points. It does **not** prove that the residual vanishes in the prescribed critical model, and it supplies no positive response at the scaling limit.

Use the unchanged zero-field critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on the unit nearest-neighbor lattice \(\mathbb Z^3\). Set
\[
 P=\{x_1=0\},\quad H=\{x_1>0\},\quad
 \theta(x_1,z)=(-x_1,z),\qquad
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,
 \quad t_x=\frac{\sigma_x+\sigma_{\theta x}}2,
 \quad X_x=q_x^2,\quad D=\{x\in H:X_x=1\}.
 \tag{DR1}
\]
The plane spins belong to the agreement sector and are included in the notation \(t\) when conditioning on that sector. For finite nonnegative source weights, write
\[
 U=\sum_xw_x\sigma_x,\quad V=\sum_y\widetilde w_y\sigma_y,
 \quad Q_U=\sum_xw_xq_x,\quad Q_V=\sum_y\widetilde w_yq_y,
 \quad F=Q_UQ_V.
 \tag{DR2}
\]
Let \(W\) be a finite even spin polynomial on \(P\) with nonnegative coefficients. A constant term causes no change in any covariance. All variables in Sections 2–5 are bounded, although their bounds can depend on the chosen finite sources.

CC supplies the following proved input. On a finite reflection-symmetric free graph, conditional on its **complete finite** set \(D\), the disagreement signs and agreement signs are independent zero-field Ising measures on their induced graphs. Upper couplings become \(2\beta_c\); plane edges are counted once. The set weight is
\[
 \rho_\Lambda(D)\ \propto\ Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda).
 \tag{DR3}
\]
This weight satisfies the FKG lattice condition. The function
\(F_\Lambda(D)=E_\Lambda(F\mid D)\) is increasing and
\(H_\Lambda(D)=E_\Lambda(W\mid D)\) is decreasing. The same statements hold after fixing any subset of the membership bits. The finite-box limits and reflection-conditioned half-space identity in CC give
\[
 B_W=-2\operatorname{Cov}_\mu(F,W)
     =-\operatorname{Cov}_\pi(v_{UV},W)\ge0,
 \quad v_{UV}=\operatorname{Cov}_\mu(U,V\mid\mathcal B),
 \quad \mathcal B=\sigma(\sigma|_P).
 \tag{DR4}
\]
We use this input with its existing attribution to the Percus–Lebowitz folded-variable method. No new finite-volume correlation-inequality method is claimed here. Root formulated the complete-reveal question and emphasized the distinction between uniqueness of the original state and uniqueness on a conditioned doubled-coupling domain. Root and this author should therefore not independently certify this note.

## 2. Exact exhaustion with a possible residual

Choose any deterministic enumeration \(x_1,x_2,\ldots\) of \(H\). Let
\[
 \mathcal D_m=\sigma(X_{x_1},\ldots,X_{x_m}),\quad
 A_m=E(F\mid\mathcal D_m),\quad C_m=E(W\mid\mathcal D_m),
 \quad \mathcal D_\infty=\sigma(D).
 \tag{DR5}
\]
For each step, conditional on \(\mathcal D_{k-1}\), define
\[
 \begin{split}
 p_k&=P(X_{x_k}=1\mid\mathcal D_{k-1}),\\
 a_{k,b}&=E(F\mid\mathcal D_{k-1},X_{x_k}=b),\\
 c_{k,b}&=E(W\mid\mathcal D_{k-1},X_{x_k}=b),\\
 \delta a_k&=a_{k,1}-a_{k,0},\qquad
 \delta c_k=c_{k,0}-c_{k,1}.
 \end{split}
 \tag{DR6}
\]

**Theorem DR-A.** Both differences in DR6 are nonnegative almost surely. For every \(m\),
\[
 \begin{split}
 B_W&=2\sum_{k=1}^m E[p_k(1-p_k)\delta a_k\delta c_k]+R_m,\\
 R_m&=-2E\operatorname{Cov}(F,W\mid\mathcal D_m)\ge0.
 \end{split}
 \tag{DR7}
\]
The full infinite identity is
\[
 \boxed{\quad
 B_W=2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k]
       +R_D(F,W),\qquad
 R_D(F,W)=-2E\operatorname{Cov}(F,W\mid\sigma(D))\ge0.
 \quad}
 \tag{DR8}
\]
Moreover,
\[
 \operatorname{Cov}(F,W\mid\sigma(D))\le0\quad\text{almost surely}.
 \tag{DR9}
\]
The captured series equals
\(-2\operatorname{Cov}(E(F\mid D),E(W\mid D))\), independently of the enumeration. It equals all of \(B_W\) if and only if the conditional covariance in DR9 is zero almost surely.

**Proof.** Fix any finite assignment of membership bits. In every sufficiently large finite free box, the conditional set law still satisfies the FKG lattice condition. Conditional sector independence first integrates the signs; increasing \(F_\Lambda\) and decreasing \(H_\Lambda\) then imply
\[
 \operatorname{Cov}_{\mu_\Lambda}(F,W\mid\text{the assignment})\le0.
 \tag{DR10}
\]
FKG stochastic monotonicity in one fixed membership bit also gives the signs in DR6 in finite volume. All quantities conditional on this finite assignment are ratios of finite cylinder expectations. The denominator stays positive by finite energy; consequently their limits give DR10 and DR6 for \(\mu\). This passage uses no conditional law given an infinite assignment.

The martingale increments have the elementary form
\[
 A_k-A_{k-1}=(X_{x_k}-p_k)\delta a_k,
 \qquad C_k-C_{k-1}=-(X_{x_k}-p_k)\delta c_k.
 \tag{DR11}
\]
Orthogonality of increments at different steps yields
\[
 \operatorname{Cov}(A_m,C_m)
 =-\sum_{k\le m}E[p_k(1-p_k)\delta a_k\delta c_k].
 \tag{DR12}
\]
The law of total covariance gives DR7, including the residual sign by DR10. Bounded martingale convergence applies simultaneously to \(E(F\mid\mathcal D_m)\), \(E(W\mid\mathcal D_m)\), and \(E(FW\mid\mathcal D_m)\). Their limits show DR9, convergence of the residual to \(R_D\), and DR8. In particular the nonnegative series is finite. The characterization of equality follows from DR9. \(\square\)

The statement DR8 is stronger than retaining all finite-prefix lower bounds separately, but it deliberately retains a residual. Neither a vanishing original tail nor finite-volume sector independence removes that residual without another argument.

### 2.1. Physical finite energy makes every reveal nondegenerate

The two physical vertices \(x,\theta x\), for \(x\in H\), are not adjacent. Conditional on every other original spin, they are independent Bernoulli spins with local fields \(h_+,h_-\), each of absolute value at most \(6\beta_c\). Hence
\[
 P(X_x=1\mid\text{all other spins})
 =\frac{1-\tanh h_+\tanh h_-}{2}.
 \tag{DR13}
\]
Every membership bit at another upper vertex is measurable with respect to these other spins. Taking conditional expectations proves, uniformly over every finite reveal history,
\[
 \varepsilon_\beta\le p_k\le1-\varepsilon_\beta,
 \qquad \varepsilon_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{DR14}
\]
Thus the unpaid amplitude in DR8 is in the product of the two responses, rather than in the possibility that a fixed membership bit has zero conditional probability. In particular
\[
 B_W\ge2\varepsilon_\beta(1-\varepsilon_\beta)
       \sum_{k\le m}E[\delta a_k\delta c_k].
 \tag{DR15}
\]

### 2.2. Adaptive and stopped reveals

The same assertions hold if the next unrevealed vertex is selected measurably from the revealed membership bits and an independent random seed. The filtration includes the seed, chosen locations, and revealed bits. Conditional on a seed and a finite history, the event specifies only a finite membership assignment; its choice of locations reveals no additional spin information. The signs, DR14, and the increment calculation therefore still hold.

For a bounded stopping time \(\tau\), replace the sum by
\(\sum_kE[\mathbf1_{\{k\le\tau\}}p_k(1-p_k)\delta a_k\delta c_k]\)
and the residual by \(-2E\operatorname{Cov}(F,W\mid\mathcal D_\tau)\).
This residual is nonnegative because every stopped finite history has DR10. For an almost surely finite stopping time, apply the bounded result to \(\tau\wedge m\) and use bounded martingale convergence and monotone convergence of the nonnegative summands. An adaptive reveal which eventually covers every vertex has terminal sigma field \(\sigma(D)\) together with the independent seed. Its captured infinite sum is the same as in DR8. Adaptive selection can organize a lower-bound witness; it cannot enlarge the total captured covariance past the same residual.

## 3. What would pay the residual

The local folded exponent still identifies a conditional **Gibbs specification** in infinite volume. For almost every complete \(D\), the conditional distribution of the disagreement signs given \((D,t)\) is a Gibbs state on the induced graph \(D\) at coupling \(2\beta_c\). It is not thereby identified with a free state or with a state independent of \(t\).

To justify this specification precisely, vary finitely many disagreement signs while fixing \(D\), all agreement signs, and all remaining disagreement signs. This changes finitely many pairs of original spins. The original finite-set DLR kernel applies. In its folded exponent, every term involving a varied disagreement sign is \(2\beta_c q_xq_y\) along an edge whose two endpoints lie in \(D\). The remaining exponent is constant during this variation. This is exactly the finite conditional kernel of the induced disagreement graph, with the exterior disagreement signs as boundary values. Disintegration gives the claimed kernel for almost every \((D,t)\).

Let \(L_R\) be nested finite upper boxes exhausting \(H\) and containing the support of \(F\). For a fixed \(D\), write \(F_D\) for the same polynomial in the signs on \(D\), setting absent \(q_x\) to zero. Define
\[
 \omega_{F,R}(D)
 =\sup_\eta\gamma_{D\cap L_R}^{\eta}(F_D)
  -\inf_\eta\gamma_{D\cap L_R}^{\eta}(F_D),
 \qquad \omega_{F,\infty}(D)=\lim_{R\to\infty}\omega_{F,R}(D).
 \tag{DR16}
\]
Here \(\eta\) ranges over all exterior sign boundary values on the induced disagreement graph. Only a finite neighboring shell matters at a fixed \(R\), so the extrema are measurable functions of \(D\). The intervals of possible expectations decrease with \(R\): a larger-volume expectation is a mixture of smaller-volume expectations with their induced boundaries. Thus the displayed limit exists and is nonnegative.

**Theorem DR-B.** With \(\operatorname{osc}(W)=\sup W-\inf W\),
\[
 0\le R_D(F,W)
 \le\frac{\operatorname{osc}(W)}2\,E\omega_{F,\infty}(D).
 \tag{DR17}
\]
In particular, vanishing averaged boundary oscillation for this source polynomial is sufficient for complete exhaustion. Uniqueness of the disagreement Gibbs state for almost every induced domain is a stronger sufficient condition.

**Proof.** Let \(m(D,t)=E(F\mid D,t)\). The conditional DLR statement puts \(m(D,t)\), for almost every \((D,t)\), in every closed interval used in DR16, hence in their intersection, of length \(\omega_{F,\infty}(D)\). Since \(W\) is measurable in the agreement sector,
\[
 \operatorname{Cov}(F,W\mid D)=\operatorname{Cov}(m(D,t),W\mid D).
\]
For any bounded random variables with respective ranges of length \(a,b\), their covariance has absolute value at most \(ab/4\). One proof applies Cauchy–Schwarz and the variance bound \(\operatorname{Var}Z\le(\sup Z-\inf Z)^2/4\). Multiply this conditional bound by two, use DR9, and average to obtain DR17. \(\square\)

The uniqueness/tail triviality of the original \(\beta_c\) state does not directly verify DR17. The conditioned specification has doubled coupling and a random induced domain. Moreover the sigma-field interchange
\[
 \bigcap_R\big(\sigma(D)\vee\sigma(\text{outside }L_R)\big)
 \stackrel{?}{=}\sigma(D)\vee\bigcap_R\sigma(\text{outside }L_R)
 \tag{DR18}
\]
cannot be used as a general identity. A simple calibration is independent fair spins \((S_n)_{n\in\mathbb Z}\) with derived variables \(Y_n=S_nS_{n+1}\). The spin tail is trivial. For every \(R\), the complete sequence \(Y\) and one spin outside \([-R,R]\) reconstruct \(S_0\) by a finite product; hence \(S_0\) belongs to the left-hand intersection with \(Y\) in place of \(D\). It is not measurable from \(Y\), because global spin flip preserves \(Y\) and makes either value of \(S_0\) equally likely. This example only refutes the general sigma-field manipulation; it is not a counterexample within the prescribed folded critical Ising model.

### 3.1. Cases with an exact exhaustion already available

If \(F=\sum_x d_x q_x^2=\sum_xd_xX_x\), then \(F\) is \(D\)-measurable and \(R_D=0\) directly. Revealing its finite support exhausts its response. This applies to a diagonal source polynomial, including a single-spin conditional variance, and does not replace the off-diagonal terms in a general \(Q_UQ_V\).

There is also a finite-component localization of the possible residual. For two distinct roots \(x,y\), if either is absent from \(D\), their product is zero. If a root belongs to a finite connected component of the **site-induced graph** \(D\), the disagreement DLR kernel on that component is the finite free Ising measure, independent of exterior disagreement signs and the agreement sector. If both roots lie in that component, its two-point expectation is a function of \(D\) alone. If the other root lies elsewhere, the product expectation is zero because the finite component has zero one-point mean. Consequently
\[
 \operatorname{Cov}(q_xq_y,W\mid D)=0
 \quad\text{unless both distinct roots belong to infinite components of }D.
 \tag{DR19}
\]
Diagonal products have zero residual separately. Equation DR19 supplies a sufficient geometric reduction, not an assertion that these infinite site components are absent. These are not FK clusters or current clusters, and no theorem about another cluster representation is substituted for this condition.

## 4. Source masks preserve positivity

For a finite array \(a_{xy}\ge0\), define
\[
 F_a=\sum_{x,y\in H}a_{xy}q_xq_y,
 \qquad B(a,W)=-2\operatorname{Cov}(F_a,W).
 \tag{DR20}
\]
Apply CC to \(U=\sigma_x,V=\sigma_y\) one pair at a time. It follows that every term and every nonnegative submask has nonnegative response. The preceding reveal and residual statements also apply to such masks, because their finite-domain conditional expectations are sums of increasing two-point terms. In particular, partitioning source pairs partitions \(B\) into nonnegative contributions without a cancellation.

Take a nonnegative finite plane linear source \(T=\sum_{i\in P}t_i\sigma_i\) and \(W=T^2\). Write \(G(u,v)=E_\mu\sigma_u\sigma_v\) and
\(K_T(x)=\sum_i t_iG(x,i)\). Reflection symmetry and the plane measurability of \(T\) give the exact identity
\[
 \Gamma_{xy}:=-2\operatorname{Cov}(q_xq_y,T^2)
 =\operatorname{Cov}(\sigma_x\sigma_{\theta y},T^2)
   -\operatorname{Cov}(\sigma_x\sigma_y,T^2).
 \tag{DR21}
\]
The original zero-field GKS inequality makes the second covariance nonnegative. The ordinary Lebowitz two-pair bound, applied to the first covariance and summed with \(t_it_j\ge0\), therefore yields
\[
 \boxed{\quad 0\le\Gamma_{xy}\le2K_T(x)K_T(\theta y).\quad}
 \tag{DR22}
\]
Repeated source or plane vertices are permitted: the same covariance bound remains valid, and repeated spin factors square to one. The lower bound in DR22 uses CC's reflected comparison; the ordinary upper bound alone would not give it.

## 5. Submacroscopic source pairs cannot pay a fixed trace-square witness

Assume the spatial envelope
\[
 G(x,y)\le C(1+|x-y|)^{-2\Delta},\qquad \tfrac12<\Delta<1.
 \tag{DR23}
\]
This is an explicit additional input in this section. Under the unit's unproved all-real-mesh covariance hypothesis H2 it is supplied by the already established BS2, as recorded in [linear-screening](linear-screening.md), Section 2. Nothing in Sections 2–4 requires H2 or DR23.

Fix nonnegative \(f,g\in C_c^\infty(H_{\mathbb R})\), each a positive distance from \(P_{\mathbb R}\), and nonnegative \(h\in C_c^\infty(\mathbb R^2)\). Keep the original constants \(c,\Delta\) and define
\[
 w_x=c a^{3-\Delta}f(ax),\quad
 \widetilde w_y=c a^{3-\Delta}g(ay),\qquad
 T_a=c a^{2-\Delta}\sum_{i\in P}h(ai)\sigma_i.
 \tag{DR24}
\]
The notation \(h(ai)\) uses the two tangential coordinates. Let
\[
 B_{\le r,a}=\sum_{|x-y|\le r}w_x\widetilde w_y\Gamma_{xy},
 \qquad B_a=\sum_{x,y}w_x\widetilde w_y\Gamma_{xy},
 \tag{DR25}
\]
where \(\Gamma\) is evaluated with \(T_a\).

**Theorem DR-C.** Uniformly for real \(0<a\le1\) and \(r\ge0\), with a constant depending on the fixed sources and DR23,
\[
 0\le B_{\le r,a}\le C\min\{1,a^3(1+r)^3\}.
 \tag{DR26}
\]
Consequently every \(r_a=o(a^{-1})\) gives \(B_{\le r_a,a}\to0\), and for a physical-distance cutoff \(\varepsilon\),
\[
 0\le B_{a|x-y|\le\varepsilon,a}\le C(\varepsilon+a)^3.
 \tag{DR27}
\]
In particular the exactly diagonal response is \(O(a^3)\).

**Proof.** Every source vertex is at least \(d/a\) from the plane for some fixed \(d>0\). Each summand of \(K_{T_a}(x)\) is bounded by
\(C a^{2-\Delta}a^{2\Delta}\), and there are at most \(Ca^{-2}\) plane sites in the source support. Thus
\[
 K_{T_a}(x)+K_{T_a}(\theta y)\le Ca^\Delta
 \tag{DR28}
\]
on the respective bulk supports. Equation DR22 gives \(\Gamma_{xy}\le Ca^{2\Delta}\). The product of the two bulk coefficients is at most \(Ca^{6-2\Delta}\). There are at most \(Ca^{-3}(1+r)^3\) source pairs within lattice distance \(r\), and at most \(Ca^{-6}\) source pairs in all. Summing these nonnegative terms gives DR26. The other assertions follow by substitution. \(\square\)

This is a cutoff on the **distance between the two bulk source vertices**. It is not a restriction on the position or number of revealed disagreement vertices. In particular a single reveal can influence macroscopically separated source pairs; DR26 does not bound that influence.

An immediate equivalent positive-amplitude target is now available. If \(\liminf_{a\downarrow0}B_a=b>0\), choose fixed \(\varepsilon>0\) small enough that the right side of DR27 is eventually below \(b/2\). Then
\[
 \liminf_{a\downarrow0}
 \sum_{a|x-y|>\varepsilon}w_x\widetilde w_y\Gamma_{xy}>0.
 \tag{DR29}
\]
Conversely any such separated-pair lower bound gives one for \(B_a\). No pointwise four-point scaling limit is assumed in this reduction. It identifies where a fixed positive response must be carried, without supplying that response.

For clarity about normalization, whenever \(\operatorname{Var}_\pi(T_a^2)>0\), CC's trace-square certificate is
\[
 \operatorname{Var}_\pi(v_{UV})
 \ge\frac{B_a^2}{\operatorname{Var}_\pi(T_a^2)}
 \ge\frac{B_a^2}{2(E T_a^2)^2}.
 \tag{DR30}
\]
If \(\operatorname{Var}_\pi(T_a^2)=0\), then \(B_a=0\); no division by that variance is made, and the certificate supplies only the trivial lower bound zero. The envelope DR23 bounds \(E T_a^2\) uniformly; the established trace covariance consequence of H2 makes its limit positive for nonzero \(h\). Thus the disappearing near-pair contribution cannot by itself pay a positive certificate with this deterministic Wick denominator. Under H2 alone, we do **not** infer a lower bound on the actual \(\operatorname{Var}(T_a^2)\) from a lower bound on \(E T_a^2\). A claim about normalization by the actual standard deviation would need that extra information. On the additional Gaussian bulk branch G, the inherited joint trace convergence and uniform moments supply it, but that is a conditional application, not a new proof of G or of its negation.

## 6. An exact finite off-diagonal response and reveal calibration

Consider the physical six-site ladder
\(\Lambda=\{(s,z,0):s\in\{-1,0,1\},\ z\in\{0,1\}\}\),
with all seven nearest-neighbor edges of common coupling \(\beta>0\) and free boundary. Let \(u_0,u_1\) be its two upper vertices and \(p_0,p_1\) its plane vertices. Set
\[
 F=q_{u_0}q_{u_1},\quad W=\sigma_{p_0}\sigma_{p_1},
 \qquad s=\tanh(2\beta),\quad t=\tanh\beta,
 \quad A=\cosh^2(2\beta)(1+t s^3).
 \tag{DR31}
\]
This graph was used for a different diagonal/cumulant calibration in CC. The calculation here uses an off-diagonal source pair and evaluates its reveal increments.

The folded weights are
\[
 \rho(D=\varnothing)=\frac A{A+3},\qquad
 \rho(D=\{u_0\})=\rho(D=\{u_1\})=\rho(D=\{u_0,u_1\})=\frac1{A+3}.
 \tag{DR32}
\]
Indeed the empty disagreement set has agreement partition function
\(16\cosh\beta\cosh^3(2\beta)(1+t s^3)\): its four-edge cycle has three doubled edges and one once-counted plane edge. Each other set has combined sector partition function \(16\cosh\beta\cosh(2\beta)\), either from one doubled disagreement edge or from one dangling doubled agreement edge. This proves DR32 directly, with every spin multiplicity retained.

Conditional sign expectations are
\[
 E(F\mid D)=s\mathbf1_{D=\{u_0,u_1\}},\qquad
 E(W\mid D)=
 \begin{cases}
 h_0=(t+s^3)/(1+t s^3),&D=\varnothing,\\
 t,&D\ne\varnothing.
 \end{cases}
 \tag{DR33}
\]
The cycle formula for \(h_0\) follows by summing its two even subgraphs or differentiating its partition function in the once-counted plane coupling. Since
\(h_0-t=s^3(1-t^2)/(1+t s^3)>0\),
\[
 B_W=-2\operatorname{Cov}(F,W)
 =\frac{2sA(h_0-t)}{(A+3)^2}
 =\frac{2s^4\cosh^2(2\beta)\operatorname{sech}^2\beta}{(A+3)^2}>0.
 \tag{DR34}
\]

Reveal \(X_{u_0}\) first. The first-step quantities are exactly
\[
 p=\frac2{A+3},\qquad
 \delta a=\frac s2,\qquad
 \delta c=\frac A{A+1}(h_0-t).
 \tag{DR35}
\]
They satisfy \(2p(1-p)\delta a\delta c=B_W\). The second step contributes zero: when \(X_{u_0}=0\), the source product's conditional expectation is identically zero; when \(X_{u_0}=1\), the plane correlation is identically \(t\). Thus an off-diagonal response can be strictly positive and fully captured by one bit on a solvable finite physical graph.

This computation is an exact algebraic calibration, including at the positive parameter \(\beta=\beta_c\) if used on this finite graph. It does not compare that finite graph's response to the original infinite-volume response, and does not pay a mesh-uniform amplitude. No numerical experiment or mathematical program is used here.

## 7. Remaining target and provenance

The full reveal question now has the exact alternatives in DR8 and DR17. A proof of vanishing boundary oscillation on the actual random disagreement domain would justify exhaustion. A lower bound for even a finite or stopped reveal certificate would already suffice to lower-bound the response, without first resolving full exhaustion. Neither is proved here.

For the fixed trace-square witness, DR26–29 show that a positive response must survive among macroscopically separated bulk source pairs. The original Gaussian branch would force all normalized conditional-variance responses to vanish by CC and [positive-kernel](positive-kernel.md). An original-model positive lower bound would therefore be consequential; the present upper bounds and finite calibration do not provide it. The original fixed-power full-mesh limit, its non-Gaussianity, and its full conformal covariance remain unproved.

Sources and dependency boundary:

* [conditional-cumulant](conditional-cumulant.md), CC5–12 and CC20–32: physical fold, finite-domain FKG, pair response sign, finite reveal inequality, and variance certificate. The attribution to the classical Percus–Lebowitz method stays with that proof.
* [linear-screening](linear-screening.md), Section 2 and its cited BS2: H2 supplies the spatial envelope used only in Section 5. The unit's inherited trace convergence is used only to discuss the optional scaling denominator.
* Original zero-field GKS and the ordinary Lebowitz two-pair covariance upper bound are the same classical inputs already used in CC and LS. They are used directly, without any claimed comparison of higher Ursell functions or any signed posterior-field inequality.
* DR7–19, the adaptive certificate, DR20–29, and the off-diagonal finite computation DR31–35 are the deductions written out here. No other unit is modified, and no numerical evidence is offered as a proof.
