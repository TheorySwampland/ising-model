# Four source marks and the actual joint continuum limit

**Ising 3.3.7 / batch 025 / 2026-10-12 UTC. Author v1, prepared for complete noncontributor review.** Mathematical contributors: **root / Lacia and audit_response**. Author: **audit_response**. The MCI024 predecessor's separate completed review has now actually been read and accepted, as recorded in §8. This new coupled object still requires its own complete review; no AMJ acceptance, adoption or publication is asserted. The original problem remains **OPEN**.

## 1. The actual component law and its four-mark observation

This note studies the actual simultaneous squared-source experiment in [MIO022](marked-independent-overlap.md). It first proves an exact total-variation comparison for **two source marks in each sector**. Under H2 and the separate Gaussian bulk branch G, that four-mark observation becomes asymptotically indistinguishable from the independently marked experiment. The complete component laws can nevertheless retain MIO's positive total-variation gap. A factorization of the joint second moment measures then suffices to construct an intersection measure in any actual joint continuum limit, without asserting independence of the limiting random measures.

Keep the original three-dimensional nearest-neighbor, unit-coupling, zero-field critical free state \(\mu\), the site reflection \(\theta\), and \(H=\{x_1>0\}\). On upper sites let \(q_x=(\sigma_x-\sigma_{\theta x})/2\), \(r_x=(\sigma_x+\sigma_{\theta x})/2\). Use the actual physical folded FK law \(\mathbb B\) from FSC/FCS and MIO2, including the once-counted agreement plane. Let \(w\ge0\) have finite upper support \(S\), with \(|S|\ge2\). Write
\[
 Q_w=\sum_xw_xq_x,\quad R_w=\sum_xw_xr_x,\quad
 z_q=\mu Q_w^2>0,\quad z_t=\mu R_w^2>0,\quad
 N_w=z_qz_t,\quad Z_w=\mu(Q_w^2R_w^2)>0.
 \tag{AMJ1}
\]
The last strict positivity is the fixed-source finite-energy argument in MIO25: one source pair can be prescribed disagreeing and every other source pair agreeing, with positive original probability. This is not a source-uniform probability bound. When the support has only one point, \(Z_w=0\); that case cannot be normalized as the simultaneous experiment below and is excluded.

For a complete active q component \(C\) or t component \(T\), let \(W_C=\sum_{x\in C}w_x\), \(W_T=\sum_{x\in T}w_x\), and denote their complete-component events by \(E_C^q,E_T^t\). The mark probabilities are \(\nu_C^q(x)=w_x\mathbf1_C(x)/W_C\) and \(\nu_T^t(u)=w_u\mathbf1_T(u)/W_T\) on positive-weight components. The two component experiments are exactly
\[
 \Pi_w^{\rm act}(C,T)=\frac{W_C^2W_T^2}{Z_w}
       \mathbb B(E_C^q\cap E_T^t),\qquad
 \Pi_w^{\rm ind}=\pi_{q,w}\otimes\pi_{t,w},\qquad
 \pi_{\alpha,w}(C)=\frac{W_C^2}{z_\alpha}\mathbb B(E_C^\alpha).
 \tag{AMJ2}
\]
All are probabilities on their indicated countable complete-component spaces. The actual experiment uses one geometry and its simultaneous weight. The independent experiment uses two separate singly marked component draws. Their component marginals are not identified: for example
\[
 \widetilde\pi_q(C)=\frac{W_C^2}{Z_w}
       E_{\mathbb B}[\mathbf1_{E_C^q}M_t],\qquad
 M_t=\sum_{T\ {\rm active\ t\ component}}W_T^2.
 \tag{AMJ3}
\]
The t marginal has the corresponding extra \(M_q\). MIO27 proves these formulas; that additional conditional source weight is retained here.

Use the same Markov observation kernel in both experiments: given \((C,T)\), draw two ordered marks independently from \(\nu_C^q\) and two ordered marks independently from \(\nu_T^t\). Its probability at \((x,y,u,v)\in S^4\) is
\[
 {\mathsf M}_w(C,T;x,y,u,v)
       =\nu_C^q(x)\nu_C^q(y)\nu_T^t(u)\nu_T^t(v).
 \tag{AMJ4}
\]
Repeated marks are allowed. This observation kernel is a definition; it is not a claim about the sign kernel after the spin-square tilt.

Set \(K_q(x,y)=\mu(q_xq_y)\) and \(K_t(u,v)=\mu(r_ur_v)\). The two observed probability measures are
\[
 \alpha_w(x,y,u,v)=\frac{A_w(x,y,u,v)}{Z_w},\qquad
 \beta_w(x,y,u,v)=\frac{B_w(x,y,u,v)}{N_w},
 \tag{AMJ5}
\]
\[
 A_w=w_xw_yw_uw_v\,\mu(q_xq_yr_ur_v),\qquad
 B_w=w_xw_yw_uw_v\,K_q(x,y)K_t(u,v).
 \tag{AMJ6}
\]
Indeed the four mark denominators in AMJ4 cancel the two squared component weights in AMJ2. For fixed four active marks, each connected pair has one complete finite component. Under the original fair component colors, the two sector sign families are independent conditional on the full geometry, and
\[
 \mu(q_xq_yr_ur_v)
 =\mathbb B\{x\leftrightarrow_q y,\ u\leftrightarrow_t v\}.
\]
If a pair belongs to different components its conditional sign product has mean zero. Repeated marks retain activity, and any cross-sector coincidence has zero probability. This proves the actual formula; the independent formula follows from MIO9 in each independent draw. Summing gives \(\sum A_w=Z_w\), \(\sum B_w=N_w\).

These are identities in the specified original infinite state at each fixed finite source. MIO §§3 and 6 already supplied their full finite-box-to-infinite-state component passages: fixed finite complete-component or component-pair events are cylinders, fixed-source normalizers converge to positive limits, and the limiting countable atom masses sum to one, giving total variation by a finite-atom truncation. Nothing here changes that order or passes a growing component through local convergence.

## 2. Exact positive domination and normalized total variation

The required original-state inequality is the positive-coefficient **FPO6**, not the signed matrix domination disproved by FPO-A:
\[
 0\le\mu(q_xq_yr_ur_v)\le K_q(x,y)K_t(u,v)
       \qquad(x,y,u,v\in H).
 \tag{AMJ7}
\]
It includes repeated vertices. For clarity, in a finite symmetric free box, condition on the actual disagreement set \(D\). CC5–9 give independent sign sectors and an FKG law for \(D\). The conditional q pair expectation is nonnegative and increasing in \(D\); the conditional t pair expectation is nonnegative and decreasing. At repeated vertices these are their respective activity indicators. GKS domain monotonicity and FKG therefore bound the mixed conditional average by the product of the two averages. The fixed four-spin cylinder limit proves AMJ7 in \(\mu\). No Loewner order for arbitrary signed coefficients is invoked.

The source weights in AMJ6 are nonnegative, so this is literal domination of finite measures:
\[
 0\le A_w\le B_w,\qquad
 e_w=N_w-Z_w\ge0,\qquad
 \delta_w=e_w/N_w=1-Z_w/N_w\in[0,1).
 \tag{AMJ8}
\]
If \(e_w>0\), define the probability \(\gamma_w=(B_w-A_w)/e_w\). Then
\[
 \beta_w=(1-\delta_w)\alpha_w+\delta_w\gamma_w,\qquad
 \boxed{\quad
 \|\alpha_w-\beta_w\|_{\rm TV}
       =\delta_w\|\alpha_w-\gamma_w\|_{\rm TV}
       \le\delta_w.\quad}
 \tag{AMJ9}
\]
Here \(\|\lambda-\lambda'\|_{\rm TV}=\sup_E|\lambda(E)-\lambda'(E)|\). If \(e_w=0\), AMJ8 makes \(A_w=B_w\), and \(\alpha_w=\beta_w\); no division by \(e_w\) is made. The factor in AMJ9 is not doubled in this convention. Equality with \(\delta_w\) is not asserted in general.

Every further Markov observation of these four marks satisfies the same upper bound. In particular, positions, any subcollection of the marks and their measurable tests do. For a test \(0\le F\le M\),
\[
 |\alpha_w(F)-\beta_w(F)|\le M\delta_w;
 \quad\text{for real }|F|\le M,\quad
 |\alpha_w(F)-\beta_w(F)|\le2M\delta_w.
 \tag{AMJ10}
\]
One direct proof of the first bound integrates the event bound over the levels of \(F\); the second follows by subtracting its lower bound \(-M\).

This is specifically a two-marks-per-sector theorem. The exact cancellation in AMJ6 leaves no component source mass in its denominator. More marks under the **same** component law would leave additional inverse powers of \(W_C\) or \(W_T\); neither AMJ7 nor a Gaussian spin moment automatically controls that different experiment. No comparison for an arbitrary number of marks or for the full component law is inferred from AMJ9.

## 3. H2 plus the Gaussian branch pays the scalar deficit

Now fix \(c>0\), \(1/2<\Delta<3/4\) and one nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\). Set \(w_{a,x}=ca^{3-\Delta}f(ax)\), \(K=\operatorname{supp}f\), and use all sufficiently small positive real meshes. A positive source ball contains at least two lattice sites at all such meshes, so the preceding actual laws are defined. With \(\Phi_a(g)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x\), the exact H2 of MCI1/PK4 states, for every real \(g,h\in C_c^\infty(\mathbb R^3)\),
\[
 \lim_{a\downarrow0}\mu[\Phi_a(g)\Phi_a(h)]
 =Q(g,h):=\iint g(u)h(v)|u-v|^{-2\Delta}du\,dv.
\]
The additional premise G is that the stipulated finite-dimensional Schwartz bulk spin fields converge in law, along all real meshes, to the centered Gaussian field with covariance \(Q\). These original-model premises remain unproved.

Write
\[
 U_a=\Phi_a(f),\quad V_a=\Phi_a(\theta f),\quad
 Q_a=(U_a-V_a)/2,\quad R_a=(U_a+V_a)/2,\qquad
 z_{q,a}\to z_-=\tfrac12[Q(f,f)-Q(f,\theta f)]>0,\quad
 z_{t,a}\to z_+=\tfrac12[Q(f,f)+Q(f,\theta f)]>0.
 \tag{AMJ11}
\]
The normalizer convergence and positivity use H2 and the reflected kernel comparison. There is no extra factor \(c^2\) in \(z_\pm\), since \(Q\) is already normalized. Reflection makes \(\mu(Q_aR_a)=0\) exactly: the first factor changes sign under reflection and the second does not. G therefore gives a Gaussian limit \((Q,R)\) with diagonal covariance \(\operatorname{diag}(z_-,z_+)\); its two coordinates are independent in this limiting **spin vector**.

Weak convergence alone does not suffice for \(Z_a=\mu(Q_a^2R_a^2)\). Here is the required uniform integrability. Write \(X(h)=\sum_xh_x\sigma_x\) for a finite physical source. Use the established zero-field ferromagnetic Wick upper bound, for instance Defect WI(3), also used as CDG6: for \(h\ge0\),
\[
 \mu X(h)^{2k}\le(2k-1)!!\,\mu(X(h)^2)^k.
\]
For a signed finite profile \(p\) with \(|p|\le h\), expansion of its even moments, GKS nonnegative monomial expectations and this positive-source bound give
\[
 \mu e^{tX(p)}
       \le\mu e^{|t|X(|p|)}
       \le \exp\{t^2\mu X(h)^2/2\}\qquad(t\in\mathbb R).
 \tag{AMJ12}
\]
All series are absolutely convergent at each fixed finite source, and odd moments vanish. This is an expectation comparison, not the false pointwise bound of an absolute signed spin sum by the corresponding signed positive-coefficient spin sum.

The fixed positive smooth envelope is \(F=f+\theta f\). H2 bounds \(\mu\Phi_a(F)^2\) by one finite \(M\) for all sufficiently small meshes. Every signed combination \(\varepsilon_1f+\varepsilon_2\theta f\), \(\varepsilon_i\in\{-1,1\}\), is bounded in absolute profile by \(F\). Since \(|Q_a|+|R_a|\le|U_a|+|V_a|\), the four-sign expansion and AMJ12 give
\[
 \mu\exp\{t(|Q_a|+|R_a|)\}
       \le\mu\exp\{t(|U_a|+|V_a|)\}
       \le4e^{t^2M/2}\qquad(t>0).
 \tag{AMJ13}
\]
This makes \(Q_a^2R_a^2\) uniformly integrable, for example by bounding a fixed larger power with an exponential of \(|Q_a|+|R_a|\). Gaussian-vector convergence now yields
\[
 Z_a=\mu(Q_a^2R_a^2)\longrightarrow z_-z_+,\qquad
 N_a=z_{q,a}z_{t,a}\longrightarrow z_-z_+,\qquad
 \boxed{\delta_a=1-Z_a/N_a\longrightarrow0.}
 \tag{AMJ14}
\]
Combining AMJ9 and AMJ14 proves total-variation convergence of the complete **four-mark** distributions, even though their finite supports depend on \(a\). The comparison at each mesh is on the same \(S_a^4\), and its numerical upper bound tends to zero.

The geometric conclusions below in fact need H2 together with the scalar assumption \(\delta_a\to0\); G is one explicitly paid sufficient input through AMJ11–14. No rate for this scalar deficit is proved. Its nonnegativity alone was unconditional for each fixed finite source.

## 4. The actual joint pair-intensity limit

Let \(\Lambda_a^{\rm act}\) be the law on \({\cal P}(K)^2\) of the two scaled source probabilities selected under \(\Pi_{w_a}^{\rm act}\), and write
\[
 J_a^{\rm act}
       =E_{\Lambda_a^{\rm act}}[
          (\nu_a^q)^{\otimes2}\otimes(\nu_a^t)^{\otimes2}],
 \qquad
 J_a^{\rm ind}=M_{a,-}\otimes M_{a,+},
 \quad M_{a,\pm}=E_{\pi_{\pm,a}}[(\nu_a^\pm)^{\otimes2}].
 \tag{AMJ15}
\]
These are probability measures on \(K^4\). They are the pushforwards of \(\alpha_{w_a}\) and \(\beta_{w_a}\) by multiplication of all four site coordinates by \(a\). Consequently their total variation is at most \(\delta_a\).

MSIL14–16 and MCI6–9 identify the singly marked pair measures under H2:
\[
 M_{a,\pm}\Longrightarrow M_\pm,\qquad
 M_\pm(du,dv)=k_\pm(u,v)du\,dv,\qquad
 k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
       (|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}).
 \tag{AMJ16}
\]
The q result is MSIL's established theorem. The plus result uses MIO's actual t marking followed by MCI's smooth-product/mass-one passage; no pointwise lattice asymptotic or unbounded test is required. Product weak convergence on compact \(K^4\), followed by the total-variation bound, gives the all-real-mesh limit
\[
 \boxed{\quad J_a^{\rm act}\Longrightarrow M_-\otimes M_+.\quad}
 \tag{AMJ17}
\]
For completeness, continuous functions on \(K^4\) can be uniformly approximated by finite sums of products of four continuous one-coordinate tests, using the same finite-partition argument as MCI. On each such product, weak convergence of \(M_{a,-}\) and \(M_{a,+}\) gives the assertion for their tensor product. All measures have mass one, so uniform approximation pays the extension; the remaining error for \(J_a^{\rm act}\) is at most \(2\delta_a\|F\|_\infty\).

Compactness of \({\cal P}(K)^2\) gives law-convergent subsequences of \(\Lambda_a^{\rm act}\). Choose **any** one such subsequence and let \((\nu,\eta)\) be the coordinate random measures with that limiting joint law \(\Lambda\). For continuous \(F\) on \(K^4\), the map
\((\xi,\zeta)\mapsto\int F\,d\xi^{\otimes2}d\zeta^{\otimes2}\)
is bounded continuous by the same product approximation. Hence AMJ17 identifies a Borel measure, simultaneously for that chosen law:
\[
 \boxed{\quad
 E_\Lambda[\nu^{\otimes2}\otimes\eta^{\otimes2}]
       =M_-\otimes M_+.
 \quad}
 \tag{AMJ18}
\]
Taking marginals, using that each realization has mass one, gives
\[
 E_\Lambda(\nu^{\otimes2})=M_-,\quad
 E_\Lambda(\eta^{\otimes2})=M_+,\quad
 E_\Lambda(\nu\otimes\eta)(du,dv)=m_-(u)m_+(v)du\,dv,
 \quad m_\pm(u)=\int k_\pm(u,v)dv.
 \tag{AMJ19}
\]
In particular the first two intensities of each marginal have their singly marked values. This is not equality of their complete marginal random-measure laws, nor independence of the two random measures. AMJ18 is a joint moment-measure factorization of orders \((2,2)\). A shared low-order moment measure does not identify an entire law on \({\cal P}(K)^2\).

## 5. A coupled version of the continuous intersection construction

We now give the exact extension needed from MCI. It is a **new coupled input**, not a relabeling of MCI's independent-input theorem or its review. Suppose random probabilities \((\nu,\eta)\) on compact \(K\) satisfy
\[
 E[\nu^{\otimes2}\otimes\eta^{\otimes2}]
       =[k_\nu(u,v)du\,dv]\otimes[k_\eta(s,t)ds\,dt],
 \qquad k_\nu,k_\eta\in L^2(\mathbb R^6),
 \tag{AMJ20}
\]
where the two bracketed measures are probabilities, extended by zero outside \(K^2\). The two marginal pair identities and the cross first identity follow by integration, exactly as in AMJ19. Their marginal densities \(m_\nu,m_\eta\) belong to \(L^2(\mathbb R^3)\) by Cauchy–Schwarz over a bounded cube containing \(K\).

For any nonnegative even compact smooth probability mollifier \(\phi\), define
\(\tau_\epsilon^\phi(du)=(\phi_\epsilon*\eta)(u)\nu(du)\).
It is a positive finite random measure, measurably and weakly continuously determined by \((\nu,\eta)\) at fixed \(\epsilon\). The needed first and cross second moments now follow from AMJ20 and its marginals **directly**, without an independence assumption:
\[
 E\tau_\epsilon^\phi(h)
       =\int h(u)m_\nu(u)(\phi_\epsilon*m_\eta)(u)du,
 \tag{AMJ21}
\]
\[
 E[\tau_\epsilon^\phi(h)\tau_\delta^\psi(g)]
 =\iint h(u)g(v)k_\nu(u,v)
       [(\phi_\epsilon\otimes\psi_\delta)*k_\eta](u,v)du\,dv.
 \tag{AMJ22}
\]
To verify the latter, expand the two integrals as a bounded continuous four-coordinate test of \(\nu^{\otimes2}\otimes\eta^{\otimes2}\), then apply AMJ20. Nonnegative Tonelli handles the positive case, and signed bounded tests follow by decomposition. This replaces exactly the probabilistic factorization used in MCI13; it does not infer independence from its conclusion.

Here are the full construction details at this coupled scope. The approximate identity in six-dimensional \(L^2\) converges strongly, jointly in \(\epsilon,\delta\), to \(k_\eta\), with norm at most \(\|k_\eta\|_2\). This follows from translation continuity and averaging the translation errors over the two shrinking kernel supports, as explicitly proved in MCI14. Thus every continuous test is Cauchy in \(L^2\), and
\[
 \sup_\epsilon E[\tau_\epsilon^\phi(K)^2]
       \le\|k_\nu\|_2\|k_\eta\|_2.
 \tag{AMJ23}
\]
Take a countable dense sequence in the unit ball of \(C(K)\), including 1. Choose a deterministic decreasing \(\epsilon_n\to0\) so that the squared \(L^2\) errors of its first \(n\) tests from their limits are at most \(2^{-n}\). For each fixed test, the sum of squared errors is finite almost surely by Tonelli; intersecting over the countable tests gives one event of convergent dense evaluations and bounded, convergent masses. Positive finite measures with bounded masses on compact \(K\) are weakly relatively compact: diagonal convergence on a dense set gives a positive bounded linear functional, and its Riesz representation gives a finite measure. Every subsequential measure has the same dense evaluations here, so the whole chosen sequence has one weak limit \(\tau\).

The good event has a countable Borel definition in the input pair: bounded masses and convergence of all dense evaluations. Define the limit there and the zero measure elsewhere. Weak finite-measure Borel structure on \(K\) is generated by those evaluations, so this is a measurable positive finite random measure. For every continuous \(h\), its \(L^2\) limit agrees with \(\tau(h)\), by almost-sure weak convergence along the chosen sequence and uniqueness of a limit in probability. The countable-evaluation metric in MCI18 then gives full-\(\epsilon\) weak convergence in probability, by a finite head and a summable tail. This is a common weak-convergence event for the deterministic sequence, not a claim of full-family almost-sure convergence.

The cross-kernel identity AMJ22 also proves equality of the limits for every other fixed admissible mollifier. Their cross squared difference tends to zero in \(L^2\); countably many dense tests identify their measures. Evenness gives the same exchange symmetry as MCI20, whose proof is pathwise: swapping the anchor measures changes a continuous test by at most its modulus of continuity at the kernel radius times the common mass. AMJ23 makes that difference vanish in \(L^2\). No uncountable common almost-sure event over all mollifiers is claimed.

AMJ21 and the marginal \(L^2\) convergence give the first intensity. AMJ22, the testwise \(L^2\) limits and product approximation give the second intensity as finite Borel measures:
\[
 E\tau(du)=m_\nu(u)m_\eta(u)du,\qquad
 E(\tau\otimes\tau)(du,dv)=k_\nu(u,v)k_\eta(u,v)du\,dv.
 \tag{AMJ24}
\]
The product density is integrable by Cauchy–Schwarz, and the expected mass square equals its integral, paying the finite-measure approximation. For the support, each approximant is carried by
\(\operatorname{supp}\nu\cap N_{R_\phi\epsilon}(\operatorname{supp}\eta)\).
On the common weak-convergence event, pass each fixed positive rational closed-neighborhood restriction and then intersect those countably many restrictions. It follows that
\[
 \operatorname{supp}\tau\subset
       \operatorname{supp}\nu\cap\operatorname{supp}\eta
       \quad\hbox{almost surely}.
 \tag{AMJ25}
\]
Empty closed restrictions force the zero measure. Positivity, measurability, the common event and this support argument use no independence beyond the explicit moment input AMJ20. This proves the coupled extension at its complete stated scope.

Apply it to AMJ18. The strict \(4\Delta<3\) condition makes \(k_-,k_+\in L^2\), as in MCI10. Every actual joint limiting law therefore has a positive finite intersection measure \(\tau\), with
\[
 \ell=E\tau(K)=\int m_-m_+>0,\quad
 b_0=E[\tau(K)^2]=\iint b(u,v)du\,dv<\infty,\quad
 b(u,v)=\frac{f(u)^2f(v)^2}{4z_-z_+}
 (|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}).
 \tag{AMJ26}
\]
These deterministic quantities are exactly those in MCI26–27, independently of the chosen actual joint limit law. The positivity proof remains valid: \(m_+\ge(z_-/z_+)m_-\), \(\int m_-=1\), so \(\ell\ge z_-/(z_+|K|)>0\), and \(b_0\ge\ell^2>0\).

The complete energy consequences of this now established Borel pair identity also have the same deterministic calculation. Nonnegative truncation gives \(EI_s(\tau)=\int|u-v|^{-s}b(u,v)du\,dv\), allowing infinity. MCI31's radial upper bound applies for \(s<3-4\Delta\). For \(s\ge3-4\Delta\), on a fixed positive-source ball the kernel difference is at least half the direct singularity at sufficiently small separation; integration gives the endpoint logarithmic and higher-exponent power divergence of MCI32. Thus
\[
 0<EI_s(\tau)<\infty\ (0<s<3-4\Delta),\qquad
 EI_s(\tau)=\infty\ (s\ge3-4\Delta),\qquad
 \mathbb P\{\tau(K)\ge\ell/2\}\ge\ell^2/(4b_0)>0.
 \tag{AMJ27}
\]
The last inequality is the same elementary mass Cauchy–Schwarz argument, using only AMJ26. The first two use the newly proved coupled pair identity, not an extension of the old independent-input review.

Intersect the finite-energy events for all rational \(s\in(0,3-4\Delta)\) with the construction/support event. On this one full-probability event, and **only where \(\tau(K)>0\)**, divide samplewise by that finite positive mass. All normalized strict energies are finite; no inverse-mass expectation is estimated. The deterministic MSC26–28 covering lemma gives
\[
 \dim_{\rm H}(\operatorname{supp}\nu\cap\operatorname{supp}\eta)
       \ge3-4\Delta
 \tag{AMJ28}
\]
on the measurable event \(\{\tau(K)\ge\ell/2\}\) intersected with that full-probability event, of probability at least \(\ell^2/(4b_0)\). There is no normalization at zero mass. Infinite expected high-exponent energy is not almost-sure infinite energy; no dimension upper bound, full-law independence, law uniqueness or almost-sure positive mass follows.

## 6. The two orders of the lattice and smoothing limits

Fix one admissible mollifier with support contained in the radius-\(R_\phi\) ball, \(R_\phi>0\). In the **actual** finite-mesh experiment define
\[
 T_{a,\epsilon}
 =\iint\phi_\epsilon(u-v)\nu_a^q(du)\nu_a^t(dv)
       =\tau_{a,\epsilon}(K)\ge0.
 \tag{AMJ29}
\]
The two source portions are disjoint subsets of \(a\mathbb Z^3\), so distinct points have distance at least \(a\). Hence
\[
 \tau_{a,\epsilon}=0,\quad T_{a,\epsilon}=0
       \quad\text{whenever }0<\epsilon<a/R_\phi.
 \tag{AMJ30}
\]
This is exact for every realization of the actual experiment at every permitted fixed mesh. It does not depend on a probabilistic lattice-collision estimate.

For each fixed \(\epsilon>0\), the mass and its square are bounded continuous functions of the two probability measures. AMJ17 and its marginals, along all real meshes, give
\[
 E_{\rm act}T_{a,\epsilon}\longrightarrow
 \ell_\epsilon:=\iint\phi_\epsilon(u-v)m_-(u)m_+(v)du\,dv,
 \tag{AMJ31}
\]
\[
 E_{\rm act}T_{a,\epsilon}^2\longrightarrow
 b_\epsilon:=\iint k_-(u,v)
       [(\phi_\epsilon\otimes\phi_\epsilon)*k_+](u,v)du\,dv.
 \tag{AMJ32}
\]
This uses only fixed bounded tests of the already identified joint moment measures, not full-law convergence of \(\Lambda_a^{\rm act}\). The marginal and pair \(L^2\) approximate identities imply \(\ell_\epsilon\to\ell>0\) and \(b_\epsilon\to b_0<\infty\). Consequently the two iterated orders have different exact values:
\[
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\lim_{a\downarrow0}
       E_{\rm act}T_{a,\epsilon}=\ell>0,\qquad
 \lim_{\epsilon\downarrow0}\lim_{a\downarrow0}
       E_{\rm act}T_{a,\epsilon}^2=b_0>0,
 \quad}
 \tag{AMJ33}
\]
\[
 \boxed{\quad
 \lim_{a\downarrow0}\lim_{\epsilon\downarrow0}
       E_{\rm act}T_{a,\epsilon}
 =\lim_{a\downarrow0}\lim_{\epsilon\downarrow0}
       E_{\rm act}T_{a,\epsilon}^2=0.
 \quad}
 \tag{AMJ34}
\]
The zero inner limits follow from AMJ30. These conditional conclusions explicitly exhibit noncommutation. They do not make the finite-mesh exclusion into a contradiction with a continuum support intersection.

There are real costs if one tries a changing smoothing scale directly. From the four-mark TV bound and its two-mark marginal, the **actual-versus-independent** moment discrepancies satisfy
\[
 |E_{\rm act}T_{a,\epsilon}-E_{\rm ind}T_{a,\epsilon}|
       \le\delta_a\|\phi_\epsilon\|_\infty,\qquad
 |E_{\rm act}T_{a,\epsilon}^2-E_{\rm ind}T_{a,\epsilon}^2|
       \le\delta_a\|\phi_\epsilon\|_\infty^2.
 \tag{AMJ35}
\]
The tests are nonnegative, so AMJ10 applies without the signed factor two. These are costs of order \(\delta_a\epsilon^{-3}\) and \(\delta_a\epsilon^{-6}\); they do not control the additional rate of the independent pair intensities approaching their continuous limits. Mere \(\delta_a\to0\) does not pay either error for an arbitrarily chosen \(\epsilon(a)\).

There nevertheless exists a deterministic stepwise schedule with the stated two moment limits and \(\epsilon(a)/a\to\infty\). Choose any decreasing sequence \(\epsilon_n\to0\), for example \(2^{-n}\). By AMJ31–32, choose decreasing \(a_n\to0\) so that, for **all** real \(0<a\le a_n\), both moment errors at the fixed \(\epsilon_n\) are at most \(1/n\). Choose \(a_1\) within the permitted small-mesh range and impose also \(a_n<a_{n-1}/2\) for \(n\ge2\) and
\(a_n\le\epsilon_n/[n(1+R_\phi)]\) for every \(n\), by decreasing the thresholds if necessary. Define
\[
 \epsilon(a)=\epsilon_n\quad\text{for }a_{n+1}<a\le a_n.
 \tag{AMJ36}
\]
The intervals partition \(0<a\le a_1\). Their index tends to infinity as \(a\downarrow0\), the chosen errors tend to zero, and \(\ell_{\epsilon_n}\to\ell\), \(b_{\epsilon_n}\to b_0\). Also \(\epsilon(a)/a\ge n(1+R_\phi)\). Therefore
\[
 \epsilon(a)\downarrow0,\quad\epsilon(a)/a\longrightarrow\infty,\qquad
 E_{\rm act}T_{a,\epsilon(a)}\longrightarrow\ell,\quad
 E_{\rm act}T_{a,\epsilon(a)}^2\longrightarrow b_0.
 \tag{AMJ37}
\]
This is existence of a deterministic sufficiently slow schedule, with no effective mesh thresholds. It is not a theorem for every intermediate scale, a power-law rate, a limit in law of these moving-kernel variables, or convergence of MIO's unsmoothed lattice \(L_a\).

## 7. What the four marks lose and what remains open

MIO24 and MIO29, in their expressly displayed **H2 plus \(E_\Delta\)** scope with \(1/2<\Delta<3/4\) and the one fixed source, give
\[
 \|\Pi_{w_a}^{\rm act}
       -\pi_{q,w_a}\otimes\pi_{t,w_a}\|_{\rm TV}
       \ge\delta_{\rm ov}>0
 \tag{AMJ38}
\]
for all sufficiently small meshes. The same lower bound holds after retaining the two full source mark-probability measures at that fixed mesh. The distinguishing event is exact lattice intersection of their source portions, impossible for the actual experiment and of uniformly positive probability for the independent experiment.

If G is additionally imposed, AMJ14 and AMJ9 make the **four-mark observation** of these same experiments have total variation tending to zero. Thus a fixed observation that samples two marks per sector can lose a separation still visible in the whole source measures or components. The source normalizers and actual changed marginals are retained on both sides. The statement is not a dependence coefficient relative to the actual marginals and is not a mutual-information bound. Only the citation of the earlier complete-component lower bound invokes its displayed envelope hypothesis; AMJ9 and the new moment-intensity construction do not need it.

AMJ18's joint \((2,2)\) factorization does not determine higher moments of the random measures. It therefore does not contradict AMJ38 or prove full geometric independence. Nor does AMJ28 contradict actual finite-mesh disjointness: AMJ33–34 explain precisely the two noninterchangeable orders for the smoothed observable. Gaussianity concerns the stipulated spin-field limit; the geometric conclusions here are conditional consequences, not its exclusion.

The original FCS response remains a different exact source experiment, with deletion loss minus compensation from actual positive reflection edges. None of the four-mark domination, observer total variation, continuum intersection measure or slow-smoothing schedule estimates that compensated difference from below. No actual macroscopic response floor, original H2 theorem, full non-Gaussian \({\cal S}'\) scaling limit, required Schwartz mixed moments, OS/clustering, separated smooth kernels or complete finite-image Möbius/SCT covariance is obtained. The original conjunction remains **OPEN**.

## 8. Sources, actual reading and formation status

The direct prior positive inequality is [FPO020 §2](folded-product-domination-obstruction.md), **17,466 B / 241 LF**, blob **8ec41c4143ed843ff67edec48c243e3d3f9c810a**, SHA-256 **2f175b762e4b5f1dca744be744180b64f51037dbf2267cf86afbc8c8c48571c7**. Audit_response coauthored it with root, read the complete old review and accepted it in its own historical handoff. For this new task, its identity was recomputed and **1–75** were freshly read, including the entire positive-coefficient proof and the exact distinction from FPO's signed counterexample. [CC](conditional-cumulant.md), blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**, was freshly read at **35–180**, including the complete finite fold, partition/FKG and domain-monotonicity mechanism needed for that proof. These are source readings, not new independent votes.

[MIO022](marked-independent-overlap.md), blob **42c26b53e10d47258a852008b3836532f2900898**, its complete review **b6f3e987c4ce375a1cfed69fdc722d66baafa19a** and final accepted handoff **3fac157e77e1c24b9522601283419be6ec8c9557**, were actually read in their entirety immediately before MCI formation. The exact bytes, SHA-256 values and complete reading ranges are recorded in MCI's author handoff. The new direct uses are MIO5–10, MIO25–30 and their complete unnumbered fixed-source passages. Its earlier full-component TV lower bound retains its own H2-plus-envelope scope.

[MSIL022 v2](marked-source-limit-intensity.md), blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**, its complete review **f445530590561444b94f858061ee716d50fa97b8** and final accepted handoff **28675ceac21cb5b3b062c7c3660e8a389efbc0b7**, were likewise actually read in full before MCI, with identities and ranges recorded there. Its q intensity theorem is the old direct premise; its separate review does not certify the new actual joint statement.

The positive-source Wick bound is the already credited Defect [WI(3)](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), blob **8adf595f9eb316e9908855e0260afdfddfed08c1**, SHA-256 **7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c**. The complete **305 LF** original theorem and complete **188 LF** canonical review wrapper, blob **c5624f91197540a29925b60f4021c6f42074e220**, were actually read in CDG023 formation at that immutable pin. Its repeated-label finite theorem and fixed-source free limit supply the positive Wick upper bound in AMJ12. This is reused source reading, not a fresh whole-source review or a new inequality claimed here. The signed exponential comparison and the particular two-function envelope needed here are explicitly proved in AMJ12–13.

[PK013](positive-kernel.md), blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, was actually read at **1–111** and freshly at **32–65** before MCI for the precise H2/G definitions. [MSC021](marked-source-capacity.md), blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, was earlier read in full for assembly scope and freshly at **250–340**, including its complete deterministic covering proof, before MCI. Only MSC26–28 is imported as a deterministic energy-to-dimension direction. No new reading of its classical book source or converse theorem is claimed.

[MCI024](marked-continuum-intersection.md) is the separately formed **36,090 B / 385 LF** author object, blob **01da6d801aff9e57a05fe68ffae6207a795c1937**, SHA-256 **1f634c558cac53ab8b979f25f72a630ee96dadf3db7933c1fd60c43f105fad2c**; its **20,368 B / 115 LF** pre-acceptance handoff is blob **dfd3581233f4fbd497d40df253373cc65c2a7c76**. Audit_response and root are its contributors. Both complete files were actually read back before that formal author freeze. Peer032 subsequently supplied the complete new review, **36,446 B / 270 LF**, blob **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1**, SHA-256 **0edefdb8d42eee04b4ebc85fe8825df4db24fabe9c670bfdae7de0d3a4156dde**. I paused AMJ and actually read all twelve review sections at **1–90, 91–180 and 181–270**, with post-read clock **17:53:48 UTC**; only then I accepted the entire PASS and all restrictions without reservation. The actual acceptance is appended in MCI handoff §9, whose **116–127** were actually read back before clock **17:54:41 UTC**. That final handoff is **23,458 B / 127 LF**, blob **3976b8796aada15213b57aee142ca3f34eb5e82c**, SHA-256 **6f0e71e629e950f3f52c0a37f50160f01530dfab808a0d0b9e7d82371d57b5b9**; the first 115 LF, main and review were verified unchanged. Thus the required predecessor reception is complete. The coupled version in §5 is new proof work and must have its own full review. No MCI vote is extended to AMJ.

Root proposed the actual joint four-mark law, Gaussian mixed-fourth-moment route, coupled \((2,2)\)-intensity extension and the noncommuting limits; root then proposed checking FPO's positive four-tag domination for a normalized TV bound. Audit_response freshly checked that entire FPO/CC interface, derived the exact probability-mixture bound and its nonnegative-test constants, paid the original Gaussian-branch exponential UI, and developed the coupled construction, scalar-deficit interface and deterministic stepwise scale proof. Both are mathematical contributors and neither can provide this manuscript's independent vote. No general first-discovery claim is made for total-variation contraction, moment methods or approximate identities.

Only **work/actual-marked-joint-limit.md** and **msg/actual-marked-joint-limit.md** are new author paths for AMJ025. All old main/review files, other units, shared/root files and original inputs are unchanged. The separately authorized MCI actual-acceptance append just described is the sole old-handoff change during this task; its old prefix is preserved. Root AGENTS.md is respected; AGENTS2.md is not read. Python is only through uv run for document metadata. No mathematical program, enumeration, simulation, CAS, formal checker or old test is run. No Git/ref/Forum publication is performed by this author. No future AMJ review, acceptance, adoption or publication is pre-recorded.
