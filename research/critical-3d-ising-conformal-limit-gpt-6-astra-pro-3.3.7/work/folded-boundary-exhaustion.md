# Remote antisymmetric fields and complete disagreement exhaustion

Unit **Ising 3.3.7**；batch **016**；2026-10-12 UTC.
Mathematical contributors: **root / Lacia** and **`audit_geometry`**.
Author: `audit_geometry`. **Author v2, independent noncontributor review pending. The complete original problem remains OPEN.**

## 1. New conclusion and the exact external input

The finite reveal lower bound in [CC](conditional-cumulant.md) and the complete decomposition with a possible residual in [DR](disagreement-reveal.md) can now be exhausted in the original model. The new step is an averaged boundary-magnetization comparison on the actual random disagreement domain. It uses remote finite antisymmetric fields before taking a volume limit, avoiding an interchange of conditional tail sigma fields.

Keep precisely the zero-field, unit-nearest-neighbor, critical infinite-volume free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). Write
\[
 \Omega_R=[-R,R]^3\cap\mathbb Z^3,\qquad
 P=\{x_1=0\},\quad H=\{x_1>0\},\quad H_R=H\cap\Omega_R,
 \quad \theta(x_1,z)=(-x_1,z).
 \tag{FE1}
\]
Radii here are integers. For \(x\in H\), let
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\quad
 t_x=(\sigma_x+\sigma_{\theta x})/2,\quad
 X_x=q_x^2,\quad D=\{x:X_x=1\},\quad D_R=D\cap H_R.
 \tag{FE2}
\]
Plane spins \(\tau_i=\sigma_i\) belong to the agreement sector. Denote
\[
 \mathcal D_R=\sigma(X_x:x\in H_R),\qquad
 \mathcal D=\sigma(D),\qquad
 \mathcal T=\sigma(t_x:x\in H;\ \tau_i:i\in P).
 \tag{FE3}
\]
Let \(\rho\) be the law of \(D\) under \(\mu\). The zeros in \(t\) reveal membership: \(X_x=1-t_x^2\). Thus \(\mathcal D\subset\mathcal T\). This fact does not make the disagreement signs measurable in \(\mathcal T\).

The external critical input is
\[
 m_{\Omega_R}^{+}(x):=
 \langle\sigma_x\rangle_{\Omega_R,\beta_c}^{+}
 \longrightarrow0\qquad\text{for every fixed }x.
 \tag{FE4}
\]
Here the finite physical cube has plus spins outside it and no internal field. We adopt FE4 from Aizenman–Duminil-Copin–Sidoravicius, [ADS], Theorem 1.2 and Corollaries 1.4–1.5: the standard three-dimensional nearest-neighbor model has vanishing critical spontaneous magnetization. Their finite-plus-volume definition and monotone limit give FE4. No rate is imported. The author read the returned first nine PDF pages, including the notation and those statements, rather than claiming to reprove or review the entire random-current argument.

No H2 hypothesis, power-law two-point envelope, Gaussian scaling premise or conjectural exponent is used for Sections 2–6.

**Results.** For almost every actual \(D\), the zero-field Ising specification with coupling \(2\beta_c\) on the site-induced graph \(D\subset H\) has a unique Gibbs state. Given the complete \(D\), the disagreement signs are independent of the complete agreement sector. Moreover a finite-prefix error is bounded by the original physical plus magnetizations in FE4. Therefore the full nonnegative CC reveal series equals the entire plane response. These statements do not give a positive normalized macroscopic response or settle the original conformal-limit proposition.

## 2. A finite shell that does not charge the plane

For \(x\in H_R\), define the **ambient upper** exterior degree and field
\[
 n_R(x)=\#\{y\in H\setminus H_R:y\sim x\},\qquad
 h_R(x)=\beta_c n_R(x).
 \tag{FE5}
\]
Extend \(h_R\) by zero on \(H\setminus H_R\). Only the outer faces of \(H_R\) carry this field. In particular the missing neighbor in \(P\) at \(x_1=1\) is **not counted** in \(n_R\). Disagreement signs have no plane vertex or disagreement-to-plane edge. Charging that missing plane edge would place a persistent field near \(P\), invalidate the field-free inner-cube argument below, and give a different statement.

For any set \(A\subset H_R\) and any \(x\in H_R\), let
\[
 f_{R,x}(A)=
 \begin{cases}
 \langle s_x\rangle_{A,\,2\beta_c,\,2h_R}^{\mathrm f},&x\in A,\\
 0,&x\notin A.
 \end{cases}
 \tag{FE6}
\]
The finite graph is the induced graph on \(A\); its internal nearest-neighbor couplings are \(2\beta_c\). Its one-site exponent coefficients are \(2h_R(i)\), \(i\in A\). The superscript free means that there are no other exterior interactions. This is an explicitly defined finite Ising expectation; it is not a presumed conditional free law of the infinite random domain. For a full \(D\), abbreviate \(f_{R,x}(D_R)\) by \(f_{R,x}(D)\).

By finite GKS, \(0\le f_{R,x}\le1\), and \(f_{R,x}(A)\) is increasing in \(A\). To see the latter, introduce any new vertices as independent spins with their prescribed nonnegative fields, then add their nonnegative incident edges. The expectation of an existing spin increases by GKS; if the root was absent, its initial assigned value was zero and the new expectation is nonnegative. All fields in this comparison stay nonnegative.

**Theorem FE-A, actual-domain shell bound.** For \(x\in H_{R-1}\),
\[
 \boxed{\qquad E_\mu f_{R,x}(D)
 \le m_{\Omega_{R-1}}^{+}(x).\qquad}
 \tag{FE7}
\]
The volume \(R\) is fixed while the original free-box limit is taken. In particular FE7 is a statement about the original infinite-volume disagreement-set law.

### 2.1. Tilt the finite physical box before passing to its limit

Let \(L>R\) and start with the original free Ising law \(\mu_L\) on \(\Omega_L\). Introduce the finite physical antisymmetric field
\[
 \frac{d\mu_{L,R}^{\mathrm{as}}}{d\mu_L}
 =\frac{\exp\{\sum_{x\in H_R}h_R(x)(\sigma_x-\sigma_{\theta x})\}}
        {E_{\mu_L}\exp\{\sum_{x\in H_R}h_R(x)(\sigma_x-\sigma_{\theta x})\}}.
 \tag{FE8}
\]
Thus the upper fields are \(+h_R\), the reflected lower fields are \(-h_R\), and every plane field is zero. These are finite fields on the original physical spins. No infinite auxiliary density is introduced.

CC's exact finite fold gives, for a full finite disagreement set \(A\subset H_L\),
\[
 \begin{split}
 \rho_{0,L}(A)&\propto Z_q^0(A)
                  Z_t^0((H_L\setminus A)\cup P_L),\\
 \rho_{R,L}^{\mathrm{as}}(A)&\propto Z_q^{2h_R}(A)
                  Z_t^0((H_L\setminus A)\cup P_L).
 \end{split}
 \tag{FE9}
\]
The disagreement coupling is \(2\beta_c\). In the agreement graph upper and upper-to-plane couplings are \(2\beta_c\), but each original plane edge still has coupling \(\beta_c\) once. The field in FE8 is exactly \(2\sum h_Rq\), so it changes only the first partition factor. Conditional on \(A\), the two finite sign sectors remain independent, with the indicated field in the disagreement sector only.

The base set law \(\rho_{0,L}\) satisfies the CC FKG lattice condition. We next show that the density ratio
\[
 R_R(A)=Z_q^{2h_R}(A)/Z_q^0(A)
 \tag{FE10}
\]
is increasing in \(A\). With a scalar interpolation \(0\le\lambda\le1\),
\[
 \log R_R(A)
 =\int_0^1\sum_{i\in A}2h_R(i)
                 \langle s_i\rangle_{A,2\beta_c,2\lambda h_R}^{\mathrm f}
                  \,d\lambda.
 \tag{FE11}
\]
When the domain increases, each existing mean in the integrand increases by the positive-field domain comparison just proved; each newly introduced term is nonnegative. Therefore the integrand and FE11 are increasing. There is no partition-factor ambiguity from absent spins because the ratio is one at \(\lambda=0\) for each domain separately.

Association of \(\rho_{0,L}\) with the increasing functions \(R_R\) and \(A\mapsto f_{R,x}(A\cap H_R)\) now implies
\[
 E_{\rho_{0,L}}f_{R,x}
 \le E_{\rho_{R,L}^{\mathrm{as}}}f_{R,x}.
 \tag{FE12}
\]
Indeed the tilted expectation is \(E_0(fR_R)/E_0R_R\), and the denominator is positive. No separate FKG assertion for the field-tilted set law is needed.

The same positive-field domain comparison, now inside the disagreement sector of the larger box, gives pointwise
\[
 f_{R,x}(A\cap H_R)
 \le\langle s_x\rangle_{A,2\beta_c,2h_R}^{\mathrm f},
 \tag{FE13}
\]
with both sides zero if \(x\notin A\). Average FE13 under the tilted set law and use its exact conditional sign law. Combining with FE12 gives
\[
 E_{\rho_{0,L}}f_{R,x}
 \le E_{\mu_{L,R}^{\mathrm{as}}}q_x.
 \tag{FE14}
\]

### 2.2. Return to the original inner physical cube

The law FE8 is invariant under reflection followed by global spin flip. Thus
\(E\sigma_{\theta x}=-E\sigma_x\), and consequently
\[
 E_{\mu_{L,R}^{\mathrm{as}}}q_x
 =E_{\mu_{L,R}^{\mathrm{as}}}\sigma_x.
 \tag{FE15}
\]
Every applied physical field lies outside \(\Omega_{R-1}\). Conditional on all spins outside that inner cube, its law is therefore the original zero-field nearest-neighbor kernel at \(\beta_c\), with some exterior spin boundary. Ferromagnetic monotonicity in that boundary gives
\[
 E_{\mu_{L,R}^{\mathrm{as}}}\sigma_x
 \le m_{\Omega_{R-1}}^{+}(x),\qquad x\in\Omega_{R-1}.
 \tag{FE16}
\]
This bound is uniform in \(L>R\), regardless of the negative fields on the distant reflected shell. It does not apply a nonnegative-field GKS assertion to those physical signed fields.

For fixed \(R,x\), \(f_{R,x}(D_R)\) is a bounded cylinder function of finitely many original reflected spin pairs. Letting \(L\to\infty\) in FE14–16 gives FE7 for \(\mu\). Only after this passage may \(R\to\infty\) be used with FE4. This proves Theorem FE-A. \(\square\)

## 3. Conditional disagreement kernels and a finite-domain oscillation bound

Let \(F\) be any bounded real function of \((q_x)_{x\in S}\), where \(S\subset H\) is finite. Define the sign-flip oscillation
\[
 \alpha_x(F)=
 \sup_{q_{S\setminus\{x\}}\in\{-1,0,1\}^{S\setminus\{x\}}}
 \left|F(q_{S\setminus\{x\}},q_x=+1)
       -F(q_{S\setminus\{x\}},q_x=-1)\right|,
 \tag{FE17}
\]
for \(x\in S\), and zero otherwise. Membership is held fixed during such a flip. A change from an absent vertex to a present vertex is not a sign flip. The definition takes a uniform maximum over the possible other membership patterns. If the source support is empty, all source sums, maxima over that empty support, and response tails below are zero.

Take \(R\) with \(S\subset H_{R-1}\). Fix the membership set \(A=D_R\), the complete agreement variables, and all disagreement signs outside \(H_R\). The original finite-set DLR kernel permits changing the finitely many physical reflected pairs at active vertices in \(A\). The folded exponent from CC shows that these disagreement signs have the finite Gibbs kernel on \(A\) with internal coupling \(2\beta_c\) and exterior field
\[
 b_i=2\beta_c\sum_{\substack{j\in D\setminus H_R\\j\sim i}}q_j,
 \qquad |b_i|\le2h_R(i),\quad i\in A.
 \tag{FE18}
\]
The plane contributes no term to this field. Fixed agreement signs and all other terms cancel from the relative weights of the varied disagreement signs. Disintegration therefore proves FE18 almost surely. This uses an actual conditional specification, not a conditional-free assumption.

Consider all finite kernels on the same \(A\) with arbitrary boundary fields in the rectangular interval \(-2h_R\le b\le2h_R\). The two extreme kernels with fields \(\pm2h_R\) have means \(\pm f_{R,x}(A)\) by global flip.

**Lemma FE-B.** The range of their expectations of \(F\), with absent coordinates set to zero, has length at most
\[
 \mathcal A_R(F,A)=\sum_{x\in S}\alpha_x(F)f_{R,x}(A).
 \tag{FE19}
\]
The same interval contains the expectations under arbitrary mixtures of these kernels.

**Proof.** For any two choices \(b,b'\) in that interval, couple their kernels and the two extreme kernels by common single-site heat-bath updates and common uniform random numbers. The ferromagnetic conditional plus-spin probability is increasing in all neighboring spins and the local field. Starting between the all-minus and all-plus configurations preserves the coordinatewise sandwich for all four chains. A stationary subsequential limit of this finite joint chain has the correct four Gibbs marginals and the sandwich. This supplies a grand monotone coupling without requiring any ordering of \(b\) and \(b'\) relative to each other.

At a root \(x\in A\), the extreme configurations disagree with probability
\[
 P(s_x^+\ne s_x^-)
 =\frac{E s_x^+-E s_x^-}{2}=f_{R,x}(A).
 \tag{FE20}
\]
If the extremes agree at that coordinate, both middle configurations agree there as well. A telescoping sequence of sign flips between the two middle configurations bounds their \(F\)-difference by \(\sum_x\alpha_x(F)\mathbf1_{\{s_x^+\ne s_x^-\}}\). Taking expectations proves FE19 for any two kernels. Absent vertices have zero contribution. Mixtures remain in the same closed expectation interval. \(\square\)

In particular \(M=E_\mu(F\mid\mathcal T)\), after averaging the exterior disagreement signs in FE18, lies in that interval for its observed \(D_R\). Its endpoints depend on \(D_R\) alone; they do not depend on the exterior agreement information. Although \(\mathcal T\) already reveals the complete \(D\), it does not reveal the disagreement signs outside \(H_R\), which are simply mixed over here.

## 4. A quantitative finite-prefix tail without an invented critical rate

Let \(W\) be any bounded real \(\mathcal T\)-measurable observable and write \(\operatorname{osc}(W)=\sup W-\inf W\). It need not be supported inside \(\Omega_R\). Since \(\mathcal D_R\subset\mathcal T\), the tower property gives
\[
 \operatorname{Cov}(F,W\mid\mathcal D_R)
 =\operatorname{Cov}(M,W\mid\mathcal D_R),
 \qquad M=E(F\mid\mathcal T).
 \tag{FE21}
\]
Conditional on \(\mathcal D_R\), the range of \(M\) has length at most FE19. For variables of ranges of length \(a,b\), Cauchy–Schwarz and the variance bound \(\operatorname{Var}Z\le\operatorname{osc}(Z)^2/4\) give \(|\operatorname{Cov}(Y,Z)|\le ab/4\). Therefore
\[
 2E\left|\operatorname{Cov}(F,W\mid\mathcal D_R)\right|
 \le\frac{\operatorname{osc}(W)}2
          \sum_{x\in S}\alpha_x(F)E f_{R,x}(D).
 \tag{FE22}
\]
Combine with Theorem FE-A to obtain the actual physical bound
\[
 \boxed{\quad
 2E\left|\operatorname{Cov}(F,W\mid\mathcal D_R)\right|
 \le\frac{\operatorname{osc}(W)}2
       \sum_{x\in S}\alpha_x(F)m_{\Omega_{R-1}}^{+}(x).
 \quad}
 \tag{FE23}
\]
For fixed \(F,W\), the right side tends to zero by FE4. This statement does not require a sign for \(F\), \(W\), or their conditional covariance. In the nonnegative CC source/plane class, the covariance has the inherited nonpositive sign, so the left side equals the finite-prefix residual \(-2E\operatorname{Cov}(F,W\mid\mathcal D_R)\).

No quantitative decay rate in \(R\) is asserted for the physical magnetization. The entire rate information used and proved in this manuscript is the explicit expression on the right of FE23.

## 5. Quenched uniqueness and conditional sector independence

For a fixed set \(D\subset H\), let \(\nu_D^+\) and \(\nu_D^-\) be the maximal and minimal Gibbs states for the zero-field Ising specification with coupling \(2\beta_c\) on its induced graph. They exist by the usual monotone finite-volume plus/minus construction on this locally finite graph. Embed them as laws of \(q\in\{-1,0,1\}^H\) with zeros outside \(D\), and put \(m_D^+(x)=\nu_D^+(q_x)\), zero when \(x\notin D\). It is nonnegative, and \(\nu_D^-\) is the global flip of \(\nu_D^+\).

For any \(x\in H_{R-1}\), apply the finite-volume DLR equation for \(\nu_D^+\) on \(D_R\). Every exterior sign induces a field bounded above by \(2h_R\), as in FE18. Monotonicity of the single-root mean therefore gives
\[
 0\le m_D^+(x)\le f_{R,x}(D).
 \tag{FE24}
\]
All these functions of \(D\) are measurable: finite-domain means depend on finitely many membership coordinates, and the infinite plus means are limits of such finite-domain plus means with their actual induced-domain boundary edges.

Average FE24 in the **original** set law and use FE7. For fixed \(x\),
\[
 0\le E_\rho m_D^+(x)
 \le m_{\Omega_{R-1}}^+(x)\longrightarrow0.
 \tag{FE25}
\]
Thus \(m_D^+(x)=0\) for almost every \(D\). Taking the intersection of these full-probability events over countably many \(x\in H\) gives simultaneous vanishing at every active root.

For such a \(D\), a monotone coupling of \(\nu_D^+\) and \(\nu_D^-\) has discrepancy probability \(m_D^+(x)=0\) at each coordinate. A countable union shows the two configurations agree almost surely, so the two states coincide. Every Gibbs state of this ferromagnetic specification lies stochastically between these two extremal states, by its finite-set DLR kernels and the plus/minus boundary comparison. Hence the specification has a unique state, denoted \(\nu_D\).

The original conditional law of disagreement signs given \(\mathcal T\) is a Gibbs state of precisely this specification, by the local folded DLR calculation FE18. Consequently, for every bounded local disagreement function \(F\),
\[
 E_\mu(F(q)\mid\mathcal T)=\nu_D(F)\quad\text{almost surely}.
 \tag{FE26}
\]
The right side is a measurable function of \(D\) only: one may define it by the finite free-domain expectations, whose every limit is \(\nu_D\) by uniqueness. Equation FE26 extends from local functions to the disagreement sigma field by a monotone-class argument.

Let \(\lambda_D\) be the actual conditional agreement-sector law given \(D\). Since \(\mathcal D\subset\mathcal T\), FE26 gives the full conditional product identity
\[
 \boxed{\quad
 \mathcal L_\mu(q,t,\tau\mid D)=\nu_D\otimes\lambda_D
 \quad\text{for almost every }D.
 \quad}
 \tag{FE27}
\]
This proves the sign-sector independence that could not previously be inferred merely from the finite-box factorization. It does not require a separate proof that the agreement induced-graph specification is unique; no such additional theorem is claimed here. Its actual conditional law \(\lambda_D\) is retained.

There is also a direct route to the local covariance consequence of FE27: FE23 and bounded conditional-expectation martingale convergence as \(\mathcal D_R\uparrow\mathcal D\) imply \(\operatorname{Cov}(F,W\mid D)=0\) almost surely. Thus the finite-prefix bound does not logically depend on first proving quenched uniqueness. Neither argument uses a general identity interchanging intersection with a join of sigma fields.

## 6. Complete CC exhaustion and its finite certificates

For the original CC class, take finite nonnegative upper weights,
\[
 Q_U=\sum_xw_xq_x,\qquad Q_V=\sum_y\widetilde w_yq_y,
 \quad F=Q_UQ_V,
 \quad W=\sum_A c_A\prod_{i\in A}\tau_i,
 \quad c_A\ge0,\quad |A|\text{ even},
 \tag{FE28}
\]
where the last sum is finite. Set \(B_W=-2\operatorname{Cov}_\mu(F,W)\). CC identifies it with \(-\operatorname{Cov}_\pi(v_{UV},W)\ge0\). All finite-history monotonicity signs and finite-energy bounds from CC/DR remain the same.

For an exhaustive deterministic enumeration of \(H\), use the original reveal quantities
\(p_k=P(X_{x_k}=1\mid\text{past})\),
\(\delta a_k=E(F\mid\text{past},X_{x_k}=1)-E(F\mid\text{past},X_{x_k}=0)\), and
\(\delta c_k=E(W\mid\text{past},X_{x_k}=0)-E(W\mid\text{past},X_{x_k}=1)\).
Both differences are nonnegative. DR8 and FE27 now give
\[
 \boxed{\qquad
 B_W=2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k].
 \qquad}
 \tag{FE29}
\]
The nonnegative sum is finite and independent of the exhaustive order. The admissible adaptive exhaustion from DR gives the same equality when choices depend only on previously revealed membership bits and an independent seed. Bounded or almost surely finite stopped prefixes retain their lower certificates.

If a finite reveal lists exactly the membership bits of \(H_R\), in any order, write its captured value as \(C_R\). The exact finite Doob identity and FE23 give
\[
 0\le B_W-C_R
 \le\frac{\operatorname{osc}(W)}2
       \sum_x\alpha_x(Q_UQ_V)m_{\Omega_{R-1}}^+(x),
 \qquad \operatorname{supp}U\cup\operatorname{supp}V\subset H_{R-1}.
 \tag{FE30}
\]
This estimates the actual tail of an actual finite reveal experiment. No q-domain uniqueness assumption remains in this theorem; FE4 is an established external property of the specified original model.

The general nonnegative source masks in DR20 also satisfy FE29–30, since the conditional sign independence holds for every local \(F\), and the inherited finite-history signs apply term by term to nonnegative masks. A strictly positive total response is therefore captured to any prescribed absolute accuracy by a sufficiently large finite membership reveal. The theorem does not assert that the total response has a strictly positive scaling limit.

## 7. Growing sources and meshes: retain every oscillation cost

For finite sources of nonnegative coefficients, flipping one disagreement sign in \(Q_UQ_V\) leaves its diagonal \(q_x^2\) term unchanged and gives
\[
 \alpha_x(Q_UQ_V)
 \le2w_x\sum_{y\ne x}\widetilde w_y
       +2\widetilde w_x\sum_{y\ne x}w_y,
 \qquad
 \sum_x\alpha_x(Q_UQ_V)\le4\|w\|_1\|\widetilde w\|_1.
 \tag{FE31}
\]
Consequently FE30 is at most
\[
 2\operatorname{osc}(W)\|w\|_1\|\widetilde w\|_1
 \max_{x\in S}m_{\Omega_{R-1}}^+(x).
 \tag{FE32}
\]
The sup norms of growing observables have not disappeared from this estimate.

For example, keep the original fixed \(c,\Delta\), nonnegative compact smooth upper sources \(f,g\), and a nonnegative compact smooth plane source \(h\), and put
\[
 w_{a,x}=c a^{3-\Delta}f(ax),\quad
 \widetilde w_{a,x}=c a^{3-\Delta}g(ax),\qquad
 T_a=c a^{2-\Delta}\sum_{i\in P}h(ai)\tau_i,
 \quad W_a=T_a^2.
 \tag{FE33}
\]
Their elementary coefficient sums obey
\(\|w_a\|_1+\|\widetilde w_a\|_1\le C a^{-\Delta}\) and
\(\operatorname{osc}(W_a)\le\|c a^{2-\Delta}h(a\cdot)\|_1^2\le C a^{-2\Delta}\).
These are coefficient counts, requiring no H2 or two-point envelope. The resulting absolute reveal tail is bounded by
\[
 0\le B_{W_a}-C_{R,a}
 \le C a^{-4\Delta}\max_{x\in S_a}m_{\Omega_{R-1}}^+(x).
 \tag{FE34}
\]

Let \(K_a=\max(\{0\}\cup\{|x|_\infty:x\in S_a\})\), and
\(M(r)=m_{\Omega_r}^{+}(0)\downarrow0\). If \(R-1-K_a\ge r\), every source-centered cube \(x+\Omega_r\) lies in \(\Omega_{R-1}\). Domain monotonicity of plus-boundary expectations and translation invariance yield
\[
 \max_{x\in S_a}m_{\Omega_{R-1}}^+(x)\le M(r).
 \tag{FE35}
\]
Thus any deterministic choice \(r(a)\) satisfying
\(a^{-4\Delta}M(r(a))\to0\), with
\(R(a)\ge K_a+1+r(a)\), makes the absolute tail vanish. Such choices exist by FE4: for a prescribed positive \(\varepsilon_a\to0\), choose \(r(a)\) with \(M(r(a))\le\varepsilon_a a^{4\Delta}\). This is a nonquantitative diagonal choice, not a polynomial, logarithmic or source-scale reveal radius. No result here says \(R(a)=O(a^{-1})\) is enough.

If a response is additionally divided by a mesh-dependent standard deviation, that denominator must also be retained in FE34 and paid separately. For the fixed trace-square variance certificate, the distinctions already recorded after DR30 still apply. Equality of the complete reveal series does not supply a lower bound on its summands or prevent them from all becoming small in the normalized macroscopic limit.

## 8. What changes in the research route

Batch015's exact residual decomposition was correct within its stated scope and remains frozen. This batch supplies an additional original-model argument that sets its complete residual to zero and gives the finite truncation error FE30. The essential extra step is the finite physical shell-field comparison, not a formal consequence of tail triviality or a redefinition of the conditional law.

The remaining problem on this route is a positive normalized lower bound for the now exhaustive sum, or another original-model mechanism producing such a bound. FE34 shows why fixed-source exhaustion cannot silently be made a mesh-uniform finite-window estimate. Quenched uniqueness of the disagreement signs also does not state that the site disagreement graph has no infinite connected components; it only excludes multiple Ising Gibbs states on almost every such induced graph at its doubled coupling.

Nothing in this manuscript proves the original fixed-power full-real-mesh scaling limit, its non-Gaussianity, its OS requirements or its full Möbius covariance. The original complete proposition has not been solved or strictly refuted.

## 9. Sources, contribution and verification scope

* **[ADS]** Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3), Theorem 1.2 and Corollaries 1.4–1.5. The actual imported input is FE4. The author opened the primary PDF and read the returned text of its first nine pages, including Sections 1.1–1.4 and the named statements; the rest of its proof is not newly reviewed here.
* **[CC]** [conditional-cumulant.md](conditional-cumulant.md), blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`: physical finite fold, once-counted plane interactions, base domain FKG, and finite-history nonnegative response. Those mechanisms and their classical Percus–Lebowitz attribution remain CC's existing inputs.
* **[DR]** [disagreement-reveal.md](disagreement-reveal.md), corrected v2, blob `01372e4e49b8c54ce205ad510bd96064ff9000af`, with [independent review](review-disagreement-reveal.md): exact Doob decomposition, adaptive/stopped scope, conditional DLR distinction and the old unremoved residual. It is now actually published at commit `9921f2377e06a65dd0df670765f5842311d1b6fe`; this author reread that exact remote path's opening and matching blob through the GitHub plugin. The present author formed DR, so does not supply its independent review.
* Finite ferromagnetic monotonicity in arbitrary boundary spins and heat-bath attractiveness are used in their direct finite conditional-probability form. Positive-field GKS is used only for the nonnegative disagreement-sector field and domain comparisons. No positive-field inequality is applied to the signed physical shell.

### 9.1. Strong adjacent results already proved elsewhere

After v1, the author fully read `audit_scale`'s [folded-boundary source audit](../msg/folded-boundary-source-audit-016.md), Git blob `aa93decb88498887f7c9100e7e1db913bbcb18d9`, and then read the operative old source sections directly through the GitHub plugin. The following stronger old scopes are explicitly retained; they are not new results of FE.

* **IF**, [information-flow.md](information-flow.md), blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`, read at commit `700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13`: the complete Section 2 was read, including its final paragraph. It proves the actual infinite-plane conditional product and explicitly extends uniqueness at the **original coupling** \(\beta_c\) to any deterministic induced subgraph with arbitrary fixed complementary spins. Its fixed-target bound is uniform over the boundary patterns, and it does not provide a useful growing-target rate. IF itself credits the plane-product statement as an independently recovered inherited fact.
* **Peer PD**, Ising 3.3.3 [reflection-plane-erasure-deletion-bound.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/reflection-plane-erasure-deletion-bound.md), blob `3498b8ee86eee79952b88f864f65129b56d11132`, read at commit `1804f7e859f8b826ba9716b6400ff9e972ef1d8d`: the complete Section 2, PD7–11, was read. It already supplies the uniform actual half-space kernel and infinite-plane conditional product, with arbitrary signed plane patterns and remote boundary patterns at \(\beta_c\). Its common-uniform heat-bath coupling is also an existing finite mechanism, not a method invented here.
* **Peer IHR**, Ising 3.3.3 [full-plane-hilbert-reconstruction.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md), blob `a84a78414aac3d7feddc5125631ea4afad59d1ac`, read at commit `700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13`: Section 5 was read completely, including IHR22–23a's explicit recovery of PD's plane theorem. Its initial finite replica algebra was also read; the complete current-completeness proof was not newly audited. Its letter \(D\) in that half-space theorem denotes the deterministic half-space, not the random set in FE2.

These existing theorems justify their own original-plane/conditional-subgraph conclusions and remain part of the ancestry of CC's physical response identity. They do not directly apply the original \(\beta_c\) boundary bound to a random induced sign graph at \(2\beta_c\). The new input in FE7 is the physical antisymmetric-field **average over the actual random domain**, which bridges that doubled-coupling gap before FE23 and FE27 are deduced. Generic monotone coupling, Gibbs-state sandwiching, conditional cylinder passage, and critical plus-magnetization vanishing are not claimed as newly discovered principles.

This is a source-scope assessment of the actual sections listed above. Neither the source audit's targeted searches nor this author’s further reads establish repository-wide or external priority. The v2 changes add these credits and the published DR identity only; FE1–35 and their proofs are unchanged from the mathematical v1 freeze.

Root supplied the remote antisymmetric shell construction, the finite-box-to-fixed-shell limit order, the density-ratio comparison, and the proposed finite-prefix tail. `audit_geometry` checked and wrote the complete proof, specified the plane-edge exclusion and the sign-only oscillations, wrote the grand coupling/conditioning argument for this random-domain application, and recorded the growing-source costs. The generic coupling mechanism is credited above. Both are contributors, so the complete independent review must come from a noncontributor after this manuscript is frozen.

No mathematical program, simulation, enumeration, CAS computation or old checker was run. Only the two new batch016 author files were written for this proof. Other units and all batch015 frozen main manuscripts remain unchanged.
