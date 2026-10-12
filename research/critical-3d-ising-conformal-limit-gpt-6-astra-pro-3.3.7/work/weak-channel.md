# Weak observations of the original plane: a source-information bound at the macroscopic scale

Ising **3.3.7**, batch **014**. Author: **/root/weak_channel014**. Date: **2026-10-12 UTC**. Author candidate **v3**, awaiting completion of the non-contributor's independent review. The v1/v2 identities, focused v2 extension, and reviewer-required v3 quantifier correction after WC49 are preserved in the author handoff. No author-issued PASS. The complete original problem remains **OPEN**.

## 1. Result and scope

The main result concerns the actual observation
\[
 Y_z=\sqrt t\,\tau_z+Z_z,\qquad z\in K\subset P=\{0\}\times\mathbb Z^2,
 \quad Z_z\stackrel{\rm iid}{\sim}N(0,1),
 \tag{WC1}
\]
of one sample from the prescribed zero-field, unit nearest-neighbour, critical free Ising state \(\mu=\mu_{\beta_c}^{\mathrm f}\). The noises are independent of that entire sample. The deterministic set \(K\) may grow, and may ultimately be the complete countable plane. No Gaussian law for the microscopic spins is assumed.

For an absolutely summable real source \(U=\sum_x u_x\sigma_x\), put
\[
 b_z(U)=\sum_x |u_x|G(x,z),\qquad G(x,z)=E_\mu\sigma_x\sigma_z,
 \quad \mu^q(d\sigma)=\frac{e^{qU}}{Z(q)}\mu(d\sigma).
 \tag{WC2}
\]
Here the source tilt is a diagnostic experiment on the original state; the problem's target remains its zero-field law. Let \(P_{K,t}^q\) be the law of WC1 when the sample is drawn from \(\mu^q\). For every finite \(K\), every real \(q\), and every \(t\ge0\),
\[
 \boxed{\quad
 \operatorname{Var}_{P_{K,t}^q}\!\big(E_{\mu^q}[U\mid Y_K]\big)
 =\mathcal I_{K,t}(q)
 \le t\sum_{z\in K}b_z(U)^2 ,
 \quad}
 \tag{WC3}
\]
where \(\mathcal I_{K,t}(q)\) is the Fisher information for this actual source experiment. Consequently,
\[
 \boxed{\quad
 \|P_{K,t}^q-P_{K,t}^{q'}\|_{\rm TV}
 \le \min\left\{1,\frac{|q-q'|}{2}
          \sqrt{t\sum_{z\in K}b_z(U)^2}\right\}.
 \quad}
 \tag{WC4}
\]
The constants contain no pin count and no supremum norm of \(U\). The covariance comparison that pays WC3 is Ding--Song--Sun's Corollary 1.3 for **arbitrary signed external fields**, not a monotonicity assertion in the strength of such fields. The finite-field comparison, its transfer to the specified infinite-volume state, the posterior denominator, and the filtering calculation are given below.

For the scaling consequence assume explicitly the still-unproved envelope
\[
 ({\rm E}_\Delta)\qquad
 0\le G(x,y)\le C_0(1+|x-y|)^{-2\Delta},
 \qquad \tfrac12<\Delta<1.
 \tag{WC5}
\]
This is exactly the envelope used in AF4, a consequence of the unit's conditional H2 interface; it is not an unconditional critical-exponent theorem. Fix the prescribed pure-power form
\[
 U_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad f\in\mathcal S(\mathbb R^3;\mathbb R),\quad c>0.
 \tag{WC6}
\]
Then, uniformly for \(0<a\le1\),
\[
 \sum_{z\in P}b_z(U_a(f))^2\le C_f a^{2\Delta-2}.
 \tag{WC7}
\]
Thus \(t_a=o(a^{2-2\Delta})\) makes every fixed bounded family of these source parameters asymptotically indistinguishable in total variation, even from the **complete original plane observation**. It also makes the optimal squared prediction of each centered source tend to zero. A finite family of real Schwartz sources obeys the same conclusion. Neither separation from the plane nor compact source support is required for this upper bound.

At \(t_a=c^2\lambda_a a^{2-2\Delta}\), smooth sums of WC1 are exactly a normalized plane spin sum plus independent white-noise approximants. Under H2 alone, the fully read BS3 covariance bridge closes an explicit matching lower bound: for fixed nonzero nonnegative Schwartz \(f\), fixed nonzero nonnegative compact smooth \(h\), and any observation set containing the lattice support of \(h\), all sufficiently small meshes and all \(t_a\ge0\) satisfy
\[
 c_{f,h}\frac{\lambda_a}{1+\lambda_a}
 \le E[E(U_a(f)\mid Y_{K_a})^2]
 \le C_f\min\{1,\lambda_a\}.
 \tag{WC54}
\]
This is ordinary source information, which also exists for Gaussian fields. It does not prove AF16's nonlinear positive lower bound, and requires neither a bulk law limit nor G.

There is a second, substantially smaller ultraviolet scale. If \(k_a\asymp a^{-2}\) and \(k_at_a^2\to\infty\), the magnitudes of the observations distinguish their marginal law from pure white noise. These magnitudes are **independent of the entire Ising sample and of every source parameter**. Their effect can be removed exactly by conditioning on them, leaving a random-reliability binary channel and its genuine posterior denominator. Hence global separation from a noise reference is not a non-Gaussianity certificate.

## 2. Finite observations, source likelihoods, and the denominator

First suppose \(U\) has finite support and \(K=\{z_1,\ldots,z_k\}\) is finite. Write \(X_i=\tau_{z_i}\), let \(\phi_k\) denote the standard Gaussian density, and define
\[
 L_t(\sigma,y)=\exp\{\sqrt t\,y^{\mathsf T}X(\sigma)-tk/2\},
 \quad p_t^q(y)=E_{\mu^q}L_t(\sigma,y).
 \tag{WC8}
\]
The observation density is \(\rho_t^q(y)=\phi_k(y)p_t^q(y)\). Its conditional original-spin law is
\[
 \mu_{t,q}^{y}(d\sigma)
 =\frac{\exp\{qU(\sigma)+\sqrt t\,y^{\mathsf T}X(\sigma)-tk/2\}}
        {Z(q)p_t^q(y)}\,\mu(d\sigma).
 \tag{WC9}
\]
The term \(-tk/2\) is constant in the spin configuration precisely because \(X_i^2=1\). For finite \(U,K\), WC9 is a finite signed magnetic-field tilt with the original interaction unchanged. All its normalizing factors are strictly positive. In particular, for source parameter \(q\) relative to \(0\),
\[
 \frac{dP_{K,t}^{q}}{dP_{K,t}^{0}}(y)
 =\frac{E_\mu[e^{qU}L_t(\sigma,y)]}
        {Z(q)E_\mu L_t(\sigma,y)}
 =\frac{E_\mu[e^{qU}\mid Y=y]}{Z(q)}.
 \tag{WC10}
\]
The denominator in the middle expression is not replaced by an annealed normalization.

If one first samples the true observation marginal and then \(r\) independent posterior spin replicas, their joint law is
\[
 \phi_k(y)\,
 \frac{\prod_{\ell=1}^r L_t(\sigma^\ell,y)}
      {p_t^q(y)^{\,r-1}}\,
 \prod_{\ell=1}^r\mu^q(d\sigma^\ell)\,dy.
 \tag{WC11}
\]
This is the same normalization structure as AF24, now also displaying the source parameter. None of the subsequent bounds drops \(p_t^q\).

## 3. The signed-field comparison on the specified original state

The external input is the following precise finite-graph result of Ding, Song and Sun:
\[
 \operatorname{Cov}_{\mu_h^\Lambda}(\sigma_x,\sigma_z)
 \le E_{\mu_0^\Lambda}\sigma_x\sigma_z
 \quad\hbox{for every real external field }h
 \tag{WC12}
\]
on any finite ferromagnetic graph. The lower bound \(0\) follows from finite-graph FKG, also for signed fields. In their convention a field enters the exponent as \(\sum_x h_x\sigma_x\); this agrees with WC9. The theorem holds at every finite inverse temperature, so it imposes no high-temperature restriction here.

For completeness, their Corollary 1.3 follows from their Theorem 1.1 by applying
\[
 E_{h+\epsilon\delta_z}\sigma_x-E_{h-\epsilon\delta_z}\sigma_x
 \le E_{\epsilon\delta_z}\sigma_x-E_{-\epsilon\delta_z}\sigma_x
\]
and dividing by \(2\epsilon\) before letting \(\epsilon\downarrow0\). Differentiation is finite-dimensional and gives WC12; zero-field flip symmetry identifies the right derivative with the untruncated two-point function. Their Remarks 1.2 and 1.4 explicitly exclude an inference of monotonicity as an arbitrary signed field is multiplied by a scalar.

Here is the needed infinite-volume passage. Fix a **finite-support** real field \(h\), finitely many test spins, and free boxes \(\Lambda\uparrow\mathbb Z^3\) containing them. By the definition of the original free state,
\[
 E_{\mu_\Lambda^h}A
 =\frac{E_{\mu_\Lambda}[Ae^{\sum h_x\sigma_x}]}
        {E_{\mu_\Lambda}e^{\sum h_x\sigma_x}}
 \longrightarrow
 \frac{E_\mu[Ae^{\sum h_x\sigma_x}]}
        {E_\mu e^{\sum h_x\sigma_x}}
 =E_{\mu^h}A
 \tag{WC13}
\]
for every cylinder \(A\). The numerator and denominator are bounded cylinder functions, and the limiting denominator is strictly positive. Taking the same limit in WC12 and in FKG gives
\[
 0\le\operatorname{Cov}_{\mu^h}(\sigma_x,\sigma_z)\le G(x,z).
 \tag{WC14}
\]
No uniqueness theorem for an arbitrary infinite signed field, and no exchange of a free-box limit with \(a\downarrow0\), is used.

For \(U=\sum_xu_x\sigma_x\) and every finite-support \(h\),
\[
 \left|\operatorname{Cov}_{\mu^h}(U,X_i)\right|
 \le\sum_x|u_x|\operatorname{Cov}_{\mu^h}(\sigma_x,X_i)
 \le b_{z_i}(U).
 \tag{WC15}
\]
Thus WC15 applies pointwise to every finite observation \(y\), every \(q\), and its posterior WC9. This is a bound on a genuine signed-field covariance, obtained by an applicable external theorem; it is not an identification of that covariance with its zero-field value.

The same statements apply to an absolutely summable source, as needed for Schwartz tests. Let \(U^{(N)}\) be finite source truncations. Then
\[
 \|U^{(N)}-U\|_\infty\le\sum_{x\notin F_N}|u_x|\longrightarrow0.
 \tag{WC16}
\]
For each fixed real \(q\) and each fixed finite observation field, the tilted densities for \(qU^{(N)}\) converge uniformly to the density for \(qU\), after normalization. Hence their laws converge in total variation. Covariances with \(U^{(N)}\) and a fixed spin converge to those with \(U\); their positive bounds increase to \(b_z(U)\). This proves WC15 for the absolutely summable source posterior. This truncation is performed at each fixed \(a,q,t,K\), before a scaling limit. It does not assert a formal Gibbs law for a nonsummable random field on the whole plane.

## 4. Proof of the prediction, Fisher-information, and source-experiment bounds

Fix finite \(K\) and first any one source parameter \(q\). Use the Brownian observation
\[
 Y_s^{\mathrm B}=sX+B_s,\qquad
 \mathcal F_s=\sigma(Y_r^{\mathrm B}:0\le r\le s).
 \tag{WC17}
\]
The prior is \(\mu^q\), not an additional replica prior. Conditional on the hidden finite vector \(X\), the likelihood of this path up to \(s\), relative to a standard Brownian path, is
\[
 \exp\{X^{\mathsf T}Y_s^{\mathrm B}-s|X|^2/2\}.
\]
It depends only on the endpoint. Thus \(Y_s^{\mathrm B}/\sqrt s\) and WC1 have the same experiment for \(s>0\). The conditional mean of any bounded \(U\) is a finite sum over the \(2^k\) possible values of \(X\), even when \(U\) has an absolutely summable infinite source.

Let \(m_X(s)=E_{\mu^q}(X\mid\mathcal F_s)\) and
\[
 I_s=Y_s^{\mathrm B}-\int_0^s m_X(r)\,dr.
\]
Conditional expectation shows that \(I\) is a continuous martingale in the observation filtration, with quadratic variation \(sI_k\); after the usual augmentation, it is a standard Brownian motion. If \(\pi_s(\eta)\) is the posterior probability of \(X=\eta\), the finite quotient Itô calculation gives
\[
 d\pi_s(\eta)=\pi_s(\eta)(\eta-m_X(s))^{\mathsf T}dI_s.
\]
Multiplying by \(E_{\mu^q}(U\mid X=\eta)\) and summing proves
\[
 dm_U(s)=\operatorname{Cov}_{\mu^q}(U,X\mid\mathcal F_s)\,dI_s,
 \qquad m_U(s)=E_{\mu^q}(U\mid\mathcal F_s).
 \tag{WC18}
\]
All coefficients are bounded on a finite time interval for the fixed bounded source and finite \(K\). The exact normalized posterior in this calculation is WC9. In particular, the mean-zero assumption used for certain AF cumulant expansions is **not** imposed on \(\mu^q\).

The Itô isometry, \(m_U(0)=E_{\mu^q}U\), and WC15 now give
\[
 \operatorname{Var}_{P_{K,t}^q}m_U(t)
 =\int_0^t E_{\mu^q}
       \left|\operatorname{Cov}_{\mu^q}(U,X\mid\mathcal F_s)\right|_2^2\,ds
 \le t\sum_{z\in K}b_z(U)^2.
 \tag{WC19}
\]
This proves the prediction part of WC3 without a small-\(tk\) condition.

Differentiate the **actual** observation density with respect to \(q\). Boundedness of \(U\) and the finite mixture justify the differentiation:
\[
 \partial_q\log\rho_t^q(y)
 =E_{\mu^q}[U\mid Y=y]-E_{\mu^q}U.
 \tag{WC20}
\]
Its squared \(L^2(P_{K,t}^q)\) norm is precisely the left side of WC19. This proves the Fisher identity and bound WC3.

Write \(H_2(P,Q)=\|\sqrt{dP}-\sqrt{dQ}\|_2\), with no factor \(1/\sqrt2\). Then
\[
 \left\|\partial_q\sqrt{\rho_t^q}\right\|_2^2
 =\tfrac14\mathcal I_{K,t}(q).
 \]
Integrating along the straight parameter interval and using Minkowski gives
\[
 H_2(P_{K,t}^q,P_{K,t}^{q'})
 \le \frac{|q-q'|}{2}\sqrt{t\sum_{z\in K}b_z(U)^2}.
 \]
Finally,
\[
 \|P-Q\|_{\rm TV}
 =\tfrac12\int|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)
 \le H_2(P,Q),
\]
because \(\|\sqrt p+\sqrt q\|_2\le2\). This proves WC4, including its factor \(1/2\).

There is also an explicit finite-family statement. For
\(\mu^{\boldsymbol q}\propto\exp(\sum_{j=1}^r q_jU_j)\mu\),
the straight path from \(\boldsymbol q\) to \(\boldsymbol q'\) has source
\(W=\sum_j(q_j'-q_j)U_j\). The preceding proof yields
\[
 \|P_{K,t}^{\boldsymbol q}-P_{K,t}^{\boldsymbol q'}\|_{\rm TV}
 \le \frac{\sqrt t}{2}
 \left[\sum_{z\in K}
       \left(\sum_{j=1}^r |q_j'-q_j|b_z(U_j)\right)^2
 \right]^{1/2}.
 \tag{WC21}
\]
The estimate is uniform in the base parameter. It concerns fixed source directions; it does not furnish a uniform assertion over every microscopic field direction.

### Complete-plane extension

Define the countable observation \(Y_P\) directly from one spin sample and countably many independent Gaussian variables. If \(\sum_{z\in P}b_z(U)^2<\infty\), take finite \(K_n\uparrow P\). At fixed \(t,q,U\), conditional expectation martingale convergence gives
\[
 E_{\mu^q}[U\mid Y_{K_n}]\longrightarrow
 E_{\mu^q}[U\mid Y_P]\quad\hbox{in }L^2.
\]
WC19 therefore extends to the complete plane with the sum over \(P\).

WC4 and WC21 also extend in total variation. To verify this without assuming limiting likelihood densities, dominate the two complete observation laws by their average \(R\). If \(d=d(P-Q)/dR\), then \(d_n=E_R(d\mid Y_{K_n})\to d\) in \(L^1(R)\). Consequently
\[
 \|P-Q\|_{\rm TV}
 =\lim_{n\to\infty}\|P|_{Y_{K_n}}-Q|_{Y_{K_n}}\|_{\rm TV}.
 \tag{WC22}
\]
Apply the already uniform finite bounds. No full-plane posterior is defined by an unnormalized infinite magnetic-field product, and no pin-exhaustion limit is exchanged with a lattice limit.

## 5. Complete Schwartz-source lattice estimate

This section proves WC7 directly, retaining the exact diagonal. Let \(p=2\Delta\in(1,2)\), let \(w=az\in a\mathbb Z^3\), and set
\[
 F_a(w)=a^3\sum_{x\in\mathbb Z^3}
             |f(ax)|(a+|ax-w|)^{-p}.
 \tag{WC23}
\]
For \(0<a\le1\), a lattice shell sum gives
\[
 a^3\sum_{\substack{r\in a\mathbb Z^3\\|r|\le1}}
                    (a+|r|)^{-p}\le C_p .
 \tag{WC24}
\]
Indeed, the shell \(ma\le |r|<(m+1)a\) has at most \(C(m+1)^2\) points; its contribution is at most
\(C a^{3-p}(m+1)^{2-p}\). Summing through \(m\le a^{-1}+1\) is bounded because \(p<3\). The \(r=0\) term is \(a^{3-p}\), and is included.

The elementary inequality
\[
 (1+|w|)^p\le(1+|ax|)^p(1+|ax-w|)^p
\]
reduces the proof of a weighted bound for \(F_a\) to two regions. On \(|ax-w|\le1\), the weighted Schwartz supremum
\(\sup_v(1+|v|)^p|f(v)|\) and WC24 bound the sum. On the complement,
\((1+|ax-w|)^p/(a+|ax-w|)^p\le2^p\), and the weighted lattice sum
\(a^3\sum_x(1+|ax|)^p|f(ax)|\) is uniformly bounded. The latter follows by dominating with \((1+|ax|)^{-N}\), \(N>3\), and summing lattice shells. Hence
\[
 F_a(w)\le C_f(1+|w|)^{-2\Delta}.
 \tag{WC25}
\]
The estimate holds for all lattice \(w\), not only off the source support.

Using WC5, the exact relation
\((1+|x-z|)^{-p}=a^p(a+|ax-az|)^{-p}\), and WC6 gives
\[
 b_z(U_a(f))
 \le Cc\,a^\Delta F_a(az)
 \le C_f a^\Delta(1+|az|)^{-2\Delta}.
 \tag{WC26}
\]
The two-dimensional shell sum
\[
 a^2\sum_{z\in\mathbb Z^2}(1+|az|)^{-4\Delta}\le C_\Delta
\]
is finite uniformly in \(a\) because \(4\Delta>2\). Squaring WC26 proves WC7. Thus sources crossing the plane, tails of arbitrary real Schwartz tests, exact repeated-spin contacts, and the complete plane are all included in this particular estimate.

The same estimates also give a uniform quadratic envelope for a Schwartz source:
\[
 B_a(f):=\sum_{x,y}|u_{a,x}u_{a,y}|G(x,y)\le C_f.
 \tag{WC27}
\]
For example, insert WC25 into the first sum over \(x\), followed by the uniformly bounded weighted Schwartz lattice sum. WC14 along the source field \(qU_a\), with the fixed-\(a\) truncation argument of Section 3, gives
\(\operatorname{Var}_{\mu^{q}}U_a\le B_a(f)\).
Since \(E_\mu U_a=0\), twice integrating the second derivative of \(\log E_\mu e^{qU_a}\) yields
\[
 E_\mu e^{qU_a}\le e^{q^2B_a(f)/2}\le e^{C_fq^2/2}.
 \tag{WC28}
\]
This uniform source envelope is a consequence of the assumed WC5 and DSS; it does not prove convergence of those source laws.

## 6. Natural-scale information consequence

Set
\[
 \lambda_a=\frac{t_a}{c^2a^{2-2\Delta}}.
 \tag{WC29}
\]
For any deterministic observed subsets \(K_a\subset P\), finite or complete, WC3--WC7 give
\[
 \operatorname{Var}_{P_{K_a,t_a}^{q}}
       E_{\mu^{q}}[U_a(f)\mid Y_{K_a}]
 \le C_f\lambda_a,
 \qquad
 \|P_{K_a,t_a}^{q}-P_{K_a,t_a}^{q'}\|_{\rm TV}
 \le C_f|q-q'|\sqrt{\lambda_a}.
 \tag{WC30}
\]
The source family in each expression is the one defined by \(U_a(f)\); it is allowed to vary with \(a\) through this fixed normalization and fixed Schwartz test. For fixed \(f_1,\ldots,f_r\), WC21 likewise yields
\[
 \sup_{\boldsymbol q,\boldsymbol q'\in[-T,T]^r}
       \|P_{K_a,t_a}^{\boldsymbol q}-P_{K_a,t_a}^{\boldsymbol q'}\|_{\rm TV}
 \le C_{f_1,\ldots,f_r,T}\sqrt{\lambda_a}.
 \tag{WC31}
\]
Therefore \(\lambda_a\to0\) collapses the **full observation experiment** for every such fixed compact source-parameter set. This is stronger than saying that a finite number of smoothed output coordinates converge to noise. It is conditional on WC5, requires no Gaussian scaling branch, and does not require \(t_ak_a\le1\).

At zero source parameter the mean of \(U_a\) is zero, so WC30 controls \(E[E(U_a\mid Y)^2]\) itself. In particular, any normalized positive lower bound on this prediction energy requires observations at least of order \(a^{2-2\Delta}\). The conclusion is not a converse for nonlinear information at that scale.

## 7. Exact smooth-output interface and what a lower bound means

Fix finitely many \(h_j\in C_c^\infty(\mathbb R^2;\mathbb R)\), with their lattice supports contained in \(K_a\), and define
\[
 T_a(h)=c\,a^{2-\Delta}\sum_{z\in P}h(az)\tau_z,
 \quad O_a(h)=a\sum_{z\in P}h(az)Y_z.
 \]
At every finite \(a,t_a\), WC29 gives the identity
\[
 O_a(h)=\sqrt{\lambda_a}\,T_a(h)+W_a(h),
 \qquad W_a(h)=a\sum_z h(az)Z_z,
 \tag{WC32}
\]
where the finite Gaussian vector \(W_a\) is independent of the whole original field and has covariance
\[
 D_a(h,\widetilde h)=a^2\sum_z h(az)\widetilde h(az)
 \longrightarrow\int_{\mathbb R^2}h(z)\widetilde h(z)\,dz.
 \tag{WC33}
\]
This is an exact linear compression of the original single-spin observations. The original posterior conditioned on all WC1 remains WC9; conditioning only on the compressed outputs is a different conditional kernel.

If a chosen fixed joint vector of bulk sources and plane sums is known to converge in law, WC32--WC33 pass that convergence to its compressed noisy outputs when \(\lambda_a\to\lambda<\infty\). Moment convergence passes when the corresponding fixed moments of the inputs are known. The finite-dimensional Gaussian noise is independent before taking the limit and remains so in the product limit. These statements do not require, or prove, that the entire microscopic plane converges to a Gaussian experiment.

There is a useful finite-\(a\) lower bound that uses only ordinary covariance. At zero source parameter, set \(U=U_a(f)\), \(T=T_a(h)\), with \(D_a(h,h)>0\). Orthogonal projection onto the single observable \(O_a(h)\) gives
\[
 E[E(U\mid Y_{K_a})^2]
 \ge\frac{\lambda_a\,\operatorname{Cov}(U,T)^2}
              {D_a(h,h)+\lambda_a\operatorname{Var}(T)}.
 \tag{WC34}
\]
Thus, if the **explicit two-point interface**
\[
 \operatorname{Cov}(U_a(f),T_a(h))\to d\ne0,\qquad
 \operatorname{Var}(T_a(h))\to v<\infty
 \tag{WC35}
\]
has been supplied, and \(\lambda_a\to\lambda\in(0,\infty)\), then
\[
 \liminf E[E(U_a(f)\mid Y_{K_a})^2]
 \ge\frac{\lambda d^2}{\|h\|_{L^2}^2+\lambda v}>0.
 \tag{WC36}
\]
### Closing the two-point input using H2 alone

In v2 the author fully read and adopted [BS, Theorem BS3](boundary-screening.md) and its [complete independent review](review-boundary-screening.md). The precise additional hypothesis for this lower bound is
\[
 ({\rm H2})\qquad
 E[U_a(f)U_a(g)]\longrightarrow
 \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
 \quad\text{for every real } f,g\in C_c^\infty(\mathbb R^3),
 \tag{WC52}
\]
at the same fixed \(c,\Delta\) and over all real meshes. H2 is still unproved. The already reviewed BS argument uses its displacement-measure limit, coordinate and diagonal MMS comparisons, and integrable surface row estimates to prove both the envelope WC5 and plane/bulk covariance convergence, including Schwartz tails. The actual import here is BS16 and Theorem BS3, formulas BS18--BS19. Theorem BS4 additionally assumes a bulk law limit and is **not** needed for the following conclusion.

For the plane of height zero, BS3 supplies WC35 with
\[
 d=\int_{\mathbb R^3\times\mathbb R^2}
       f(s,z)h(w)(s^2+|z-w|^2)^{-\Delta}\,ds\,dz\,dw,
 \quad
 v=\iint_{\mathbb R^2\times\mathbb R^2}
       h(z)h(w)|z-w|^{-2\Delta}\,dz\,dw .
 \tag{WC53}
\]
Choose fixed \(f\in\mathcal S(\mathbb R^3;[0,\infty))\) and
\(h\in C_c^\infty(\mathbb R^2;[0,\infty))\), both nonzero.
Their integrals in WC53 are finite by BS3, and \(d,v>0\) because the Riesz kernel is positive and each nonzero nonnegative smooth function is positive on a nonempty open set. No separation between the supports or from the plane is needed. Put \(D=\|h\|_2^2>0\).

For every sufficiently small \(a\), the covariance in WC35 is at least \(d/2\), while \(\operatorname{Var}(T_a(h))\le 2v\) and \(D_a(h,h)\le2D\). The threshold for “sufficiently small” depends on \(f,h\), not on \(t_a\). Substituting these bounds into WC34 gives, simultaneously for every \(\lambda_a\ge0\),
\[
 E[E(U_a(f)\mid Y_{K_a})^2]
 \ge\frac{(d^2/4)\lambda_a}{2D+2v\lambda_a}
 \ge\frac{d^2}{8\max\{D,v\}}\frac{\lambda_a}{1+\lambda_a}.
 \]
The upper bound in WC30 combines with conditional Jensen and
\(E U_a(f)^2\le B_a(f)\le C_f\) from WC27 to give the upper side of WC54, after increasing \(C_f\). For \(t_a=0\), both sides vanish. For a complete observed plane, apply the same finite compression for the lower bound and the already proved complete-plane upper bound.

This proves WC54 with no exchange of an observation-strength limit and a mesh limit: it is a bound for **all** strengths at every sufficiently small mesh. In particular the natural scale is attained for ordinary macroscopic prediction under H2 alone. WC36 and WC54 are **linear source-information** lower bounds; a jointly Gaussian bulk/trace pair satisfies them as well. They do not show complete source recovery at large \(\lambda_a\), or a nonzero nonlinear excess at finite \(\lambda_a\).

More generally, for finite \(K\), let \(g=E_\mu(XU)\) and \(C=E_\mu XX^{\mathsf T}\). The exact best linear prediction bound is
\[
 t g^{\mathsf T}(I+tC)^{-1}g
 \le E[E(U\mid Y)^2]\le t\|b(U)\|_2^2.
 \tag{WC37}
\]
For a nonnegative-coefficient source \(U\), \(b=g\), so its noisy nonlinear excess satisfies
\[
 0\le F_U(t)
 \le t^2g^{\mathsf T}C(I+tC)^{-1}g
 \le t^2\|C\|_{\rm op}\|g\|_2^2.
 \tag{WC38}
\]
This follows by subtracting the left term in WC37 from the right; it is not a uniform cubic expansion. For a compact macroscopic plane window, WC5 gives \(\|C\|_{\rm op}\le C a^{2\Delta-2}\) by a two-dimensional row sum. Together with WC7, WC38 is \(F_{U_a}(t_a)\le C_f\lambda_a^2\). It does not prove a positive excess, identify a growing-dimensional weak-series coefficient, or eliminate the pin contact effects described in AF.

## 8. Exact ancillary quotient: a random-reliability binary experiment

This section holds for an arbitrary prior on \(\{\pm1\}^K\), including every \(\mu^q\); no Ising inequality or scaling assumption is needed. Write
\[
 R_i=|Y_i|,\qquad \varepsilon_i=\operatorname{sign}Y_i.
 \]
The event \(Y_i=0\) has probability zero. Conditional on the entire original spin sample, \(R_i\) has density
\[
 r_t(r)=\phi_1(r-\sqrt t)+\phi_1(r+\sqrt t),\qquad r>0,
 \tag{WC39}
\]
independent of \(X_i\). Conditional independence of the noises therefore proves that the \(R_i\) are iid and independent of the **entire original sample**, even under a source tilt. Their law carries no information about \(q\).

Conditional on \(R\) and the sample,
\[
 \Pr(\varepsilon_i=e\mid X_i=x,R_i=r)
 =\frac{e^{\sqrt t\,rex}}{2\cosh(\sqrt t\,r)}
 =\frac{1+ex\,\alpha_i}{2},
 \quad \alpha_i=\tanh(\sqrt t\,R_i)\in[0,1).
 \tag{WC40}
\]
The signs are conditionally independent. Thus the experiment is exactly a binary symmetric channel with observed, independent random reliabilities \(\alpha_i\). The radii are ancillary but should not simply be discarded: knowing them specifies the reliability of each sign.

Let \(Q_{K,t}\) be the product reference under which \(R_i\) have density WC39 and \(\varepsilon_i\) are independent fair signs, independent of \(R\). Equivalently, its individual real-coordinate density is
\(\phi_1(y)e^{-t/2}\cosh(\sqrt t\,y)\), the observation law of an independent unbiased input spin. The actual marginal density relative to this reference is
\[
 D_q(\varepsilon,\alpha)
 =E_{\mu^q}\prod_{i=1}^k(1+\varepsilon_i\alpha_iX_i)>0.
 \tag{WC41}
\]
Its posterior is exactly
\[
 \mu_{q}^{\varepsilon,\alpha}(d\sigma)
 =\frac{\prod_i(1+\varepsilon_i\alpha_iX_i(\sigma))}
             {D_q(\varepsilon,\alpha)}\,\mu^q(d\sigma).
 \tag{WC42}
\]
The source likelihood is \(D_q/D_0\); in terms of the original state it is
\[
 \frac{D_q}{D_0}
 =\frac{E_\mu[e^{qU}\prod_i(1+\varepsilon_i\alpha_iX_i)]}
        {Z(q)E_\mu\prod_i(1+\varepsilon_i\alpha_iX_i)}.
 \tag{WC43}
\]
Therefore quotienting the parameter-independent one-spin noise factor does not remove the interacting posterior denominator. For \(r\) posterior replicas the joint density relative to \(Q_{K,t}\prod_\ell\mu^q(d\sigma^\ell)\) contains the product of the \(r\) numerators in WC42 divided by \(D_q^{r-1}\).

For \(X_S=\prod_{i\in S}X_i\), Walsh expansion and orthogonality in the fair signs give the exact finite identity
\[
 D_q=\sum_{S\subset K}E_{\mu^q}X_S\,
                    \prod_{i\in S}\varepsilon_i\alpha_i,
 \quad
 \chi^2(P_{K,t}^q\|Q_{K,t})
 =\sum_{\varnothing\ne S\subset K}
       (E_{\mu^q}X_S)^2v(t)^{|S|},
 \tag{WC44}
\]
where
\[
 v(t)=E[\tanh^2(\sqrt t\,R_1)],\qquad v(t)/t\longrightarrow1
 \quad(t\downarrow0).
 \tag{WC45}
\]
To check the last limit, the even function can be evaluated at \(R_1=|Z+\sqrt t|\):
\(\tanh^2(\sqrt t Z+t)/t\to Z^2\), dominated for \(t\le1\) by \(2Z^2+2\).

At \(q=0\), only even subsets survive in WC44. Every set consists of **distinct sites**, so repeated-site factors have been accounted for exactly by the ancillary quotient. The coefficients are original spin moments, not connected cumulants. Nearby distinct pairs remain, as do higher moments and the denominator WC42. In particular, this is not a Parseval decomposition of AF16 or of the full nonlinear plane projection.

## 9. Ultraviolet normalization versus source information

Let \(W_k=N(0,I_k)\) denote pure-noise output, and let \(P_{K,t}^q\) be any of the spin-input outputs above. The statistic
\[
 A_k=\sum_{i=1}^kY_i^2
 \]
is independent of the entire spin sample under \(P_{K,t}^q\), by Section 8. Its moments are
\[
 E_{P_{K,t}^q}A_k=k(1+t),\qquad
 \operatorname{Var}_{P_{K,t}^q}A_k=2k(1+2t),
 \quad
 E_{W_k}A_k=k,\quad \operatorname{Var}_{W_k}A_k=2k.
 \tag{WC46}
\]
These formulas follow by expanding \((\sqrt t\,X_i+Z_i)^2\); the conditional distribution of each square is independent of \(X_i\), hence the squares are independent. Chebyshev at the threshold \(k(1+t/2)\) yields
\[
 \|P_{K,t}^q-W_k\|_{\rm TV}
 \ge 1-\frac{16(1+t)}{kt^2}\qquad(t>0).
 \tag{WC47}
\]
Thus for \(t_a\to0\) and \(k_at_a^2\to\infty\), noise-reference total variation tends to one, uniformly in every source parameter. This detects the identity \(\tau_z^2=1\) and not a source-dependent response.

For \(k_a\asymp a^{-2}\) and \(\lambda_a\to\lambda>0\), the quantity in this test is
\[
 k_at_a^2\asymp a^{2-4\Delta}\longrightarrow\infty
 \tag{WC48}
\]
under the target range \(\Delta>1/2\). There is even a nonempty interval of scales at which the complete source experiment collapses while this pure-noise test separates. Choose
\[
 t_a=a^\gamma,\qquad 2-2\Delta<\gamma<1.
 \]
Then \(\lambda_a\to0\), so WC31 gives source collapse, whereas \(k_at_a^2\to\infty\), so WC47 gives noise-reference separation. This is a rigorous separation of two different information questions on the actual original model, conditional only on WC5 for the source-collapse part.

Removing the one-spin factor need not give a bounded second moment against the independent-input reference. The two-site terms of WC44 imply
\[
 \chi^2(P_{K,t}^{0}\|Q_{K,t})
 \ge v(t)^2\sum_{i<j}G(z_i,z_j)^2.
 \tag{WC49}
\]
If a plane window contains at least \(\eta k\) nearest-neighbour edges, the sum is at least \(\eta k\,G(0,e)^2\), with \(G(0,e)>0\). Positivity follows already from the isolated ferromagnetic edge and correlation monotonicity, as in AF's original single-pin calibration. Hence WC49 diverges when \(k\,v(t)^2\to\infty\). In the weak-observation regime \(t\downarrow0\), WC45 makes this equivalent to \(kt^2\to\infty\). This is only an \(L^2\) divergence against that particular reference: no total-variation conclusion relative to \(Q_{K,t}\), no nonlinear-source lower bound, and no microscopic Gaussian identification is inferred from it.

### A precise Gaussian normalization benchmark

The following is an auxiliary calculation, not a model for the original plane. Take independent Gaussian coordinates of variance \(1+\lambda r_j\), where
\(r_j=j^{-(1-\Delta)}\), and compare their first \(N\) coordinates with independent variance-one coordinates. Their Hellinger affinity is exactly
\[
 A_N=\prod_{j=1}^N
       \left(\frac{2\sqrt{1+\lambda r_j}}{2+\lambda r_j}\right)^{1/2}.
 \tag{WC50}
\]
The logarithm of each factor is
\(-\lambda^2r_j^2/16+O(r_j^3)\). If \(\lambda>0\) and \(\Delta\ge1/2\), then \(\sum_jr_j^2=\infty\), and \(A_N\to0\). Therefore the finite-coordinate total variations tend to one. Both compared laws are Gaussian.

The random part of the log likelihood after subtracting its mean under the variance-one reference is
\[
 \frac12\sum_{j=1}^N
       \frac{\lambda r_j}{1+\lambda r_j}(Y_j^2-1),
 \quad\hbox{with variance}\quad
 \frac12\sum_{j=1}^N
       \left(\frac{\lambda r_j}{1+\lambda r_j}\right)^2.
 \tag{WC51}
\]
It is not an \(L^2\)-Cauchy quadratic series in this regime. Changing a deterministic Fredholm determinant counterterm cannot change that variance or the affinities of the normalized finite-dimensional laws. This elementary calculation explains why a scalar vacuum normalization is insufficient as a source-experiment convergence argument. It does not invoke a general equivalence theorem, prove a spectral asymptotic for the Ising plane, or rule out a source experiment defined using its own appropriate limiting observation law.

## 10. Contribution to the original task and remaining obstruction

The new controlled statement is WC30--WC31: under the stated two-point envelope, there is no macroscopic source information below the scale \(a^{2-2\Delta}\), including in the complete original noisy plane. It applies to finite families of the original real Schwartz bulk sources and keeps their fixed pure-power normalization. It does not need H2's Gaussian branch G, and is not obtained by extending AF35's fixed-\(tk\) expansion.

At a nonzero \(\lambda\), WC32 makes a useful smooth-output channel concrete. Under H2 alone, the adopted BS3 interface pays the two-point inputs and WC54 proves the matching scale for ordinary linear source information, uniformly over all observation strengths. Neither result proves a non-Gaussian limiting field or a positive nonlinear response. The full noisy posterior at this scale may carry information absent from every one fixed finite smooth compression. Proving or disproving that possibility requires a uniform bound on the source information discarded by compression. WC3 is a total information upper bound and does not supply that additional estimate.

AF's exact cubic identity remains valid at each finite mesh, but no growing-dimensional Taylor approximation is adopted here. WC44 treats repeated spins exactly, yet replacing its raw moments by connected moments or removing its denominator is invalid. A positive ultraviolet detector, a divergent likelihood second moment, or a positive ordinary linear Fisher information can occur without an original non-Gaussian four-point amplitude.

The following inputs remain unpaid: existence of the exponent and normalization, WC5/H2 itself, a full all-real-mesh law limit in \(\mathcal S'\), all the required Schwartz mixed moments, an original non-Gaussian positive lower bound such as AF16, OS/clustering, smooth separated kernels, and full finite-image Möbius/SCT covariance. The original target and all its quantifiers remain unchanged.

## 11. Sources, adoption boundaries, and formation record

**Repository reading.** This author fully read the local AGENTS.md, own ENTRY.md, input/problem.md and input/README.md before research; AGENTS2 was not read. The full AF main manuscript, all 562 LF, and the full AF independent review, all 352 LF, were read. One initial combined display truncated; the missing AF second half and review first half were then read separately in full. Adopted AF content is the genuine Gaussian-channel posterior, its finite filtering derivation, the exact-linear-prediction notation, and its contact/limit warnings. No old PASS is reassigned to this manuscript.

The HG main/review were searched in targeted snippets only, to locate their DSS use. They are not adopted as fully read proof packages here. PK and its review were not read or adopted. After v1 was written, the author fully read the BS main manuscript, all 359 LF, and its complete independent review, all 107 LF. The v2 import is BS16 and Theorem BS3's original bulk/plane covariance bridge under H2 alone. The author does not reissue BS's old PASS or claim a fresh audit of its historical MMS source; BS4's extra bulk-law hypothesis is not added to WC54.

**DSS primary input.** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, immutable [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), dated 28 March 2022 on the arXiv version label. Actual browser reading covered the model and field convention, Theorem 1.1, Corollary 1.3, Remarks 1.2/1.4, the entire Section 2 double induction including Lemma 2.1 and its last algebra, and both Section 3 proofs of Corollary 1.3. Overlapping actual returns cover renderer LF0--941; further text through LF1106 was displayed, but the whole thirteen-page paper and its references were not claimed as fully read. No PDF image was viewed. The principal external mathematical input WC12 belongs to DSS. WC13--WC16 supply this manuscript's required passage to the original state and source class.

**Other browsing.** The original [Aizenman--Duminil-Copin arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) was opened, and its finite switching and Wick-bound locations were searched while considering an alternative determinant bound. That alternative was not needed after the DSS source estimate; no four-dimensional estimate or unexamined whole proof is adopted. One Springer article open about Gaussian measure equivalence returned an internal error; it is not a proof source. WC50--WC51 are derived directly, without adopting that article or a general Feldman--Hájek theorem.

**Formation.** The author's initial candidates were weak smooth-output scaling, ancillary magnitude detection, and covariance/reference normalization. The exact radial independence was sent before the principal source estimate was developed. Root then explicitly proposed the conditional sign/radius quotient and asked that it be developed as a source-experiment interface. The author had independently reached its finite factorization while expanding the initial candidate, but the decision to prioritize that quotient and its placement here includes **root's recorded formation contribution**. Root subsequently proposed extending the source upper bound from separated compact bulk tests to arbitrary real Schwartz tests, including sources crossing the plane. The author verified and adopted this extension through the complete lattice sum WC23--WC27 and fixed-\(a\) source truncation. This is a second **root formation contribution**, not an independent author discovery.

After v1 had already stated the exact projection bound and displayed the needed covariance limits, root requested that the author close that input by fully reading BS3 and its review, supplied the H2-only identification, and proposed the uniform all-strength comparison \(c\lambda/(1+\lambda)\) versus \(C\min(1,\lambda)\). This **third root formation contribution** is adopted in the scope-enhanced v2 as WC52--WC54, after the complete BS package reading and the explicit constant/quantifier proof in Section 7. Root's optional fixed-source-parameter TV-separation seed is not adopted; no such converse is claimed here.

The author identified DSS Corollary 1.3 as the pointwise posterior input and formed the uniform filtering/Fisher/TV estimate, full-plane passage, and comparison of the two observation scales. General Bayesian identities, binary symmetric channels, filtering calculus, and DSS are not claimed as novel theories. The increment is their explicitly controlled application to these original source experiments, with the natural exponent and complete Schwartz/plane quantifiers.

**Execution scope.** Mathematical derivation is analytic; no simulation, no new mathematical checker, and no old checker rerun. Only this work file and its corresponding author handoff are new repository writes. No Git, Forum, other unit, guide, shared synthesis, or historical-file mutation. Version identities and the final handoff are recorded separately. This author requests independent review and does not self-certify PASS.
