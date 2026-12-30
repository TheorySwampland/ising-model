# Finite-energy coercivity and the original physical source projection

Ising 3.3.3. FEP-v1 author candidate, 2026-10-12 UTC. Sole new-argument author: /root/source_response_route. No independent complete review of this manuscript has yet been received. Parent root supplied the research question and source/overlap coordination, not the proofs below. The original full conformal-limit problem remains **OPEN**.

This manuscript closes a particular part of the published local-thermal-score interface. A uniform finite-energy estimate in the actual nearest-neighbor model bounds the local FK coin-noise budget by the variance of the corresponding deterministic physical energy. A projection identity then sends any positive full colored-density variance to a positive physical-density variance, without an assumption that the coin noise becomes negligible. The same physical quadratic source supplies exact mean responses and quantitative total-variation bounds.

The positive critical thermal ratio itself remains unproved. These results concern the unselected original physical source law, and an explicitly restricted common-q selection. They do not identify a full physical-spin statistic with the original terminal-pool Gaussian observer or pay a lower bound for its selected predictor.

## 1. Original joint law, old contracts and notation

Begin on a finite free zero-field ferromagnetic Ising graph with finite positive edge couplings J. Let μ be its original spin law, η=μ⊗μ two independent replicas, and w a nonzero deterministic nonnegative source. Put
\[
 M_i=\sum_z w_z\sigma_z^i,\quad V=E_\mu M_w^2>0,\quad
 \delta=\frac{3V^2-E_\mu M_w^4}{2V^2},\quad
 H=\frac{M_1^2+M_2^2}{2V}.
 \tag{FEP1}
\]
Here EηH=1 and VarηH=1−δ∈[0,1]. All variances below refer to the displayed probability law; μ is not the law of the replica-product coloring.

Use the original CFK base extension B of η. Set q_z=σ_z¹σ_z². Conditional on the two complete spin configurations, different edge coins are independent with
\[
 p_e=1-e^{-4J_e},\quad
 I_e=1_{\{\sigma_u^1=\sigma_v^1,\ \sigma_u^2=\sigma_v^2\}},
 \qquad P_B(\omega_e=1\mid\sigma^1,\sigma^2)=p_e I_e.
 \tag{FEP2}
\]
Write Ω for the resulting FK graph, including every isolate. This p_e is the base colored-FK coin; it is not the original sourced-current augmentation coin 1−exp(−2J_e).

Let Q=σ(q), G=σ(q,Ω) and S=σ(σ¹,σ²). Both larger fields contain Q; neither G⊂S nor S⊂G is assumed. With complete component masses W_D=Σ_(z∈D)w_z, the exact old CFK/SSG/BFV/WPV contracts, recorded as [LTS]1–5, give
\[
 \rho=\frac{\sum_D W_D^2}{V}=E_B(H\mid G),\quad
 m=E_B(H\mid Q)=E_B(\rho\mid Q),\quad
 h=E_B(\rho\mid S),
 \qquad
 v=\operatorname{Var}_B\rho,\ a=\operatorname{Var}_B m,\quad
 v_{\rm spin}=\operatorname{Var}_\eta h.
 \tag{FEP3}
\]
The notation m here is the coloring density, not a completed selection's scalar retained mass.

The original experiment P retains both independent complete ordered priors with source-pair law π(a,b)=w_aw_bG(a,b)/V, the original sourced-plus-vacuum current, the unchanged current-color/augmentation/physical-spin kernel and its actual ordinary completion. After hiding the marks and current integers, the exact unselected output laws are
\[
 P_{(q,\Omega)}=\rho B_{(q,\Omega)},\qquad
 P_{(\sigma^1,\sigma^2)}=h\eta,\qquad
 P_q=m B_q.
 \tag{FEP4}
\]
This is an output density, not a Radon–Nikodym density of the full sourced integer-current law relative to a vacuum law. Repeated marks and diagonal pairs remain included. The second independent prior and the normalized ordinary completion integrate to one for these unselected marginals; arbitrary completed selectors cannot be integrated away.

Precisely, SSG1–5 sample the generating pair (a,b), independent currents n_1 with source a△b and n_2 with empty source, and independent ordered targets (x,y) with the same π. Both integer answers on every queried edge are retained. After a queried set F, the two true residuals are S_1=(a△b)△∂z_F^1 and S_2=∂z_F^2. The original deterministic synchronous policy, proper ν≤T restriction and ordinary completion are unchanged. None of the following marginal calculations sets S_2 to empty at an intermediate record.

The source is nonnegative, so the old Wick domination and conditional Jensen give, for every integer k≥1,
\[
 E_\eta H^k\le k!,\qquad
 E_B\rho^k,\ E_Bm^k,\ E_\eta h^k\le k!,
 \qquad 0\le a\le v_{\rm spin}\le v\le1-\delta.
 \tag{FEP5}
\]
For completeness, the first bound is
E H^k≤2^(−k)Σ_(j=0)^k binom(k,j)(2j−1)!!(2k−2j−1)!!=k!, with (−1)!!=1. It is exactly the two-replica calculation preceding the old CCS CC15 conditional bound. The other moment bounds follow from FEP3. This does not pass a smaller-field moment ceiling to a larger field. In particular E H²=2−δ≤2 and E H³,E h³,E m³≤6.

## 2. A uniform nearest-neighbor energy-variance bound

Here specialize the spin graph to a finite free subgraph of Z³, with edge set E and every present nearest-neighbor edge having the same coupling β∈(0,∞). Let c_e be arbitrary deterministic finitely supported real coefficients on its edges, and write E_c=Σ_e c_e σ_uσ_v and τ_c=Var_μ E_c. There is no positivity requirement on c.

Orient each edge as (x,x+e_i), i∈{1,2,3}, and classify it by i and x modulo 3Z³:
\[
 \mathcal C_{i,r}
   =\{\{x,x+e_i\}\in E:x\bmod3=r\},\quad
 i\in\{1,2,3\},\ r\in\{0,1,2\}^3.
 \tag{FEP6}
\]
These 81 classes partition the original edges. Each class is an induced matching. Indeed, two distinct starting points in a class differ by a nonzero vector in 3Z³. Any endpoint difference differs from that vector by 0 or ±e_i and therefore has ℓ¹ distance at least two. Thus no edge joins endpoints belonging to different pairs in the same class.

Fix one class and condition on all spins outside the endpoints of its nonzero-c pairs. The pairs are conditionally independent. Given the exterior, the original Ising law on one pair has four weights proportional to exp(βst+u_es+v_et). Each endpoint has at most five other neighbors, so |u_e|,|v_e|≤5β and
\[
 \min_{s,t\in\{-1,1\}}
 P_\mu(\sigma_x=s,\sigma_{x+e_i}=t\mid\text{exterior})
 \ge \frac{e^{-22\beta}}4.
 \tag{FEP7}
\]
This bound follows directly from |βst+u_es+v_et|≤11β, numerator at least exp(−11β) and denominator at most4exp(11β). Missing boundary edges only improve the field bound.

The contribution of all E_c terms involving that pair is c_e st+A_es+B_et plus an exterior constant. The real coefficients A_e,B_e may be arbitrary: they include coefficients from other edge classes. The variational formula for variance and the orthogonality of 1,s,t,st under the uniform four-point measure imply
\[
 \begin{aligned}
 \operatorname{Var}(c_e st+A_es+B_et\mid\text{exterior})
 &\ge \frac{e^{-22\beta}}4
       \inf_b\sum_{s,t}(c_e st+A_es+B_et-b)^2\\
 &=e^{-22\beta}(c_e^2+A_e^2+B_e^2)
 \ge e^{-22\beta}c_e^2.
 \end{aligned}
 \tag{FEP8}
\]
There are no cross-pair terms in the conditional E_c because the matching is induced. Conditional independence adds the pair variances. Total variance first gives τ_c≥e^(−22β)Σ_(e∈C)c_e² for each class. Summing the 81 inequalities proves
\[
 \boxed{\quad
 \tau_c\ge\kappa_\beta\sum_e c_e^2,\qquad
 \kappa_\beta=\frac{e^{-22\beta}}{81}>0.
 \quad}
 \tag{FEP9}
\]
The constant is deliberately explicit and is not claimed optimal. The argument uses no correlation-matrix comparison theorem and no mathematical program. It applies to deterministic coefficients before any data-dependent reweighting.

For fixed finite c, all first and second moments of E_c pass through the prescribed free-box limit. Thus FEP9 holds for μ^f_(β_c) with the same κ_(β_c). At that original homogeneous critical state, LTS25 has g_*=Eμσ_0σ_e1, p_*=1−exp(−4β_c), and
\[
 Q_c=q_*\sum_e c_e^2,\quad
 q_*=\frac{(1-p_*)(1+g_*)^2}{p_*},\qquad
 \boxed{\ Q_c\le C_*\tau_c,\quad C_*=\frac{q_*}{\kappa_{\beta_c}}<\infty.\ }
 \tag{FEP10}
\]
This is a paid, pointwise estimate on the original model for every such c, including every deterministic finite c_R at every real R. It is not Q_c/τ_c→0, nor an estimate under an arbitrary selected spin law. Nonzero c has τ_c>0 by FEP9; for c=0 both τ_c and Q_c are zero.

## 3. Nonmaximal projection onto the physical spins

Return to the original joint of Section1. Since H is S-measurable and ρ=E(H|G), conditioning first on S or G gives
\[
 \operatorname{Cov}_B(h,H)=v,\qquad
 E_B[(h-m)(H-m)]
   =E_B[(\rho-m)(H-m)]
   =E_B(\rho-m)^2=v-a.
 \tag{FEP11}
\]
For the second equality, m is measurable in both larger fields, E(h|Q)=m and E(H|Q)=m. For example E(hH)=E(ρH)=Eρ², and E(mH)=Em². These identities use the actual common probability space and do not require nested larger fields.

Cauchy–Schwarz and the same conditional-projection identities give
\[
 \boxed{\quad
 \frac{v^2}{1-\delta}\le v_{\rm spin}\le v,\qquad
 \frac{(v-a)^2}{1-\delta-a}\le v_{\rm spin}-a\le v-a.
 \quad}
 \tag{FEP12}
\]
Each displayed quotient is used when its denominator is positive. If 1−δ=0, H is constant, so ρ=m=h=1 and both numerators vanish. If 1−δ−a=0, H=m almost surely; since m belongs to G and S, ρ=h=m and both gap numerators vanish. Those zero branches are assigned zero without division.

Consequently, on any one family of the original sources,
\[
 v\longrightarrow0\ \Longleftrightarrow\quad
 v_{\rm spin}\longrightarrow0,\qquad
 v-a\longrightarrow0\ \Longleftrightarrow\quad
 v_{\rm spin}-a\longrightarrow0.
 \tag{FEP13}
\]
For instance v≤sqrt((1−δ)v_spin)≤sqrt(v_spin), while v_spin≤v. The corresponding gap argument uses 0≤1−δ−a≤1. This does not compare different scale families or different probability laws.

The witness H itself is a physical statistic of the same source. Both hη and mη are probability measures and have the same q marginal. Their exact H responses are
\[
 E_{h\eta}H-E_\eta H=v,\qquad
 E_{h\eta}H-E_{m\eta}H=v-a.
 \tag{FEP14}
\]
The second reference is the q-matched physical measure mη. It is not the fresh spin law on a terminal deleted graph.

There are direct uniform distributional bounds stronger than going through the fourth power of v in LTS24:
\[
 \boxed{\quad
 \|h\eta-\eta\|_{\rm TV}\ge\frac{v^2}{16},\qquad
 \|h\eta-m\eta\|_{\rm TV}\ge\frac{(v-a)^2}{24}.
 \quad}
 \tag{FEP15}
\]
We use TV=one half of the L¹ density difference. Weighted Cauchy gives v²≤E|h−1|·E(|h−1|H²). Hölder and FEP5 give E(hH²)≤(Eh³)^(1/3)(EH³)^(2/3)≤6; hence the second factor is at most6+2=8. This proves the first bound. Replacing h−1 by h−m gives (v−a)²≤E|h−m|·E(|h−m|H²); the second factor is at most E((h+m)H²)≤12. This proves the second. All measures and moments here are the original unselected ones.

## 4. Closing the additional thermal-noise condition

Keep the old LTS definitions for an arbitrary deterministic finite real energy score:
\[
 L_c=E_c(\sigma^1)+E_c(\sigma^2),\quad
 D_c=\frac{\operatorname{Cov}_\mu(M_w^2,E_c)}V,\quad
 T_c=\sum_e c_e\left(\frac{4\omega_e}{p_e}
                -2\,1_{\{q_u=q_v\}}\right).
 \tag{FEP16}
\]
The local likelihood, exact score and conditional coin-noise proofs remain LTS's contributions. Specifically, E(T_c|S)=L_c, Var L_c=2τ_c, Var T_c=2τ_c+4Q_c and Cov(ρ,T_c)=D_c. These are statements on B before any completed selection.

Their already proved Cauchy witnesses are
\[
 v\ge\frac{D_c^2}{2\tau_c+4Q_c},\qquad
 v-a\ge
 \frac{(|D_c|-\sqrt{2a\tau_c})_+^2}{2\tau_c+4Q_c}.
 \tag{FEP17}
\]
They are LTS16 and LTS19, not new score identities here. In particular the second estimate uses the true conditional-q subtraction and retains its actual a.

At the original nearest-neighbor critical state define, for τ_c>0,
\[
 d_c=\frac{|D_c|}{\sqrt{2\tau_c}},\qquad A_*=1+2C_*,
 \qquad
 v\ge\frac{d_c^2}{A_*},\quad
 v_{\rm spin}\ge\frac{d_c^4}{A_*^2(1-\delta)}.
 \tag{FEP18}
\]
For c=0 define d_c=0 and use the zero lower bound. These inequalities combine FEP10, FEP17 and FEP12. They do not assume that Q_c is asymptotically smaller than τ_c. Cov(H,L_c)=D_c also gives d_c²≤1−δ by Cauchy, so all zero cases are consistent.

The same combination beyond the q field is
\[
 v-a\ge\frac{(d_c-\sqrt a)_+^2}{A_*},\qquad
 v_{\rm spin}-a
   \ge\frac{(d_c-\sqrt a)_+^4}{A_*^2(1-\delta-a)}.
 \tag{FEP19}
\]
If the latter denominator is zero, FEP17 and the zero-gap argument force its numerator to be zero. No inverse a or source-mass estimate has been assumed.

The exact physical H responses and their total-variation consequences can be recorded without the projection denominator:
\[
 \begin{aligned}
 E_{h\eta}H-E_\eta H&\ge d_c^2/A_*,
 &\|h\eta-\eta\|_{\rm TV}&\ge d_c^4/(16A_*^2),\\
 E_{h\eta}H-E_{m\eta}H&\ge(d_c-\sqrt a)_+^2/A_*,
 &\|h\eta-m\eta\|_{\rm TV}
   &\ge(d_c-\sqrt a)_+^4/(24A_*^2).
 \end{aligned}
 \tag{FEP20}
\]
This closes an additional interface in the stated conditional theorem: a positive thermal ratio now suffices for physical-density separation with a fixed nearest-neighbor constant. It does not prove that the thermal ratio is positive.

## 5. A restricted same-q selection, with its true normalizers

The projection step has a precisely delimited original-selection extension. On the already constructed original joint fix a nonnegative Q-measurable γ=γ(q), with
\[
 0<b_\gamma=E_B\gamma<\infty,\qquad
 0<n_\gamma=E_P\gamma=E_B(\gamma\rho)=E_B(\gamma m)<\infty,
 \qquad \theta_\gamma=n_\gamma/b_\gamma.
 \tag{FEP21}
\]
These are actual masses on different original laws. They need not be equal. If nγ=0 there is no normalized selected output and no quotient below is asserted. At a fixed finite or summable source, H is deterministically bounded, so bγ<∞ supplies all weighted source moments; positivity of nγ remains part of the displayed hypothesis.

Let Bγ=γB/bγ and ηγ=γη/bγ. Because γ belongs to Q⊂G∩S, conditional expectations on the support of γ preserve the exact three functions:
\[
 E_{B_\gamma}(H\mid G)=\rho,\quad
 E_{B_\gamma}(H\mid Q)=m,\quad
 E_{B_\gamma}(\rho\mid S)=h,\qquad
 E_{B_\gamma}H=E_{B_\gamma}\rho=E_{B_\gamma}m=E_{\eta_\gamma}h
  =\theta_\gamma.
 \tag{FEP22}
\]
For example, test against a bounded G-measurable function and multiply the original projection identity by γ. Truncations of γ and fixed-source boundedness justify the integrable case; the same argument applies to the other two fields. No observer-unmeasurable factor is cancelled.

Retaining the same physical kernel and the original generating priors, FEP4 gives
\[
 (P^\gamma)_{\rm spin}
   =\frac{\gamma h}{n_\gamma}\eta
   =\frac h{\theta_\gamma}\eta_\gamma,\qquad
 \nu_\gamma^{\,q}
   =\frac{\gamma m}{n_\gamma}\eta
   =\frac m{\theta_\gamma}\eta_\gamma.
 \tag{FEP23}
\]
The two measures have the same selected q marginal. This is a deliberately restricted selector of q; it is not a claim that an actual attachment/completion selector j_F is Q-measurable.

Write vγ=Var_(Bγ)ρ, aγ=Var_(Bγ)m, sγ=Var_(Bγ)H and v_(spin,γ)=Var_(ηγ)h. The identical centered proof gives
\[
 \begin{gathered}
 v_{{\rm spin},\gamma}\ge v_\gamma^2/s_\gamma,\qquad
 v_{{\rm spin},\gamma}-a_\gamma
   \ge (v_\gamma-a_\gamma)^2/(s_\gamma-a_\gamma),\\
 E_{(P^\gamma)_{\rm spin}}H-E_{\eta_\gamma}H
       =v_\gamma/\theta_\gamma,\qquad
 E_{(P^\gamma)_{\rm spin}}H-E_{\nu_\gamma^{\,q}}H
       =(v_\gamma-a_\gamma)/\theta_\gamma.
 \end{gathered}
 \tag{FEP24}
\]
The zero-variance conventions are those of FEP12 with common mean θγ. The variance of the normalized density h/θγ is v_(spin,γ)/θγ², so its external normalization is not discarded. These identities provide neither uniform bounds on the weighted moments nor a positive nγ. Replica independence and the unselected thermal variance calculation have not been asserted under Bγ. In particular FEP10 and FEP18–20 are not automatically reweighted by γ, let alone by a general integer-current/mark-dependent completed j.

## 6. Original critical construction and real-scale conclusions

The application uses the actual original critical free state, at each fixed real R≥1, with
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 V_R=E_{\mu_{\beta_c}^{\mathrm f}}
         \left(\sum_z w_R(z)\sigma_z\right)^2,\qquad
 \pi_R(a,b)=w_R(a)w_R(b)G_c(a,b)/V_R.
 \tag{FEP25}
\]
The source and its exterior V_R normalization have not been replaced by a root-only or terminal retained mass. Both complete ordered pair priors are restored, including collisions and diagonal marks, and the true second residual is preserved by the original current experiment.

At a fixed finite source, use the already paid CFK/SSG complete-component critical construction and the original conditional physical kernel. It includes complete raw current components, all integer counts, and the separate full base-FK components. It is not inferred solely from cylinder convergence or from an identification of ordinary independent FK with the physical current joint.

At each fixed real R restore the full summable w_R. Spin-source sums converge uniformly by their deterministic ℓ¹ tails, V_R stays positive, and the old full-source density contracts pass ρ,m,h and their fixed-source moments on the prescribed base and original output laws. The finite-source event that all four original marks lie in a source set D has probability (V_D/V_R)², not V_D/V_R. The unselected second pair and ordinary completion integrate to one only after that full probability law has been retained. The common-q weighting in Section5 is defined on that completed limiting law; no integer cap is put before it.

For FEP9, keep c finite first and pass bounded local energy moments through the free boxes. For every fixed R, the chosen deterministic c_R is finite, so the same proof applies directly. There is no need to exchange a derivative with R→∞, to differentiate a scale-dependent prior, or to take a limit of random-domain Gibbs measures. No local thermal derivative is newly constructed here.

Now let ℛ be any specified unbounded family of real R. Suppose deterministic finite c_R satisfies τ_(c_R)>0 and
\[
 \liminf_{\substack{R\to\infty\\R\in\mathcal R}}d_{c_R}=d_*>0.
 \tag{FEP26}
\]
This is the unproved positive thermal input. Since 0≤d_c≤1, it is a finite condition. Pointwise FEP18–20 then imply, on this same family,
\[
 \begin{gathered}
 \liminf v_R\ge d_*^2/A_*,\qquad
 \liminf v_{{\rm spin},R}\ge d_*^4/A_*^2,\qquad
 \liminf\|h_R\eta-\eta\|_{\rm TV}\ge d_*^4/(16A_*^2).\\
 a_R\to0\ \Longrightarrow\quad
 \liminf(v_{{\rm spin},R}-a_R)\ge d_*^4/A_*^2,\quad
 \liminf\|h_R\eta-m_R\eta\|_{\rm TV}\ge d_*^4/(24A_*^2).
 \end{gathered}
 \tag{FEP27}
\]
The corresponding lower H mean responses are d_*²/A_* by FEP20. The extra assumption a_R→0, if used, is required on ℛ itself. No intersection of different logarithmic-density families, real-scale subsequences or other E_eta sets is inferred.

The formerly stronger LTS28 assumption Q_c/τ_c→0 still has a separate purpose. If Δ_c^spin=Covη(h,L_c), LTS22 and FEP10 give only
\[
 \frac{|D_c-\Delta_c^{\rm spin}|}{\sqrt{2\tau_c}}
 \le\sqrt{2(Q_c/\tau_c)(v-v_{\rm spin})}
 \le\sqrt{2C_*(v-v_{\rm spin})}.
 \tag{FEP28}
\]
This bound need not vanish under FEP26. The new H witness and physical-density variance floor do not preserve the asymptotic response of that particular local energy score. FEP9 also does not prove super-volume energy variance or τ_(c_R)/R³→∞.

## 7. Source comparison, failed shortcuts and remaining obligations

[GCV] already proves the saturating projection conclusion h≈H in its particular complete-graph Gaussian sequence. The general nonmaximal and common-q Hilbert-space inequalities here retain that priority. No complete-graph counterexample is needed for FEP9–28, and no conclusion about the fixed nearest-neighbor critical model is drawn from GCV's sequence.

The directly read peer338 B23/B25 results retain their own original ordinary-FK law and single ordered source-weighted stopped-history experiment. B23's actual first-query/cavity floor decays with scale. B25's additive retained-outside covariance and its six-query star boundary use that exact history target and normalization. Neither is used here as a lower bound for D_c²/τ_c, as a comparison to the complete colored-FK physical kernel, or as a theorem about this unit's selected two-prior terminal Gaussian observer. Their full reviews and actual old formation/acceptance stages were read; that does not constitute a new review vote.

SSG33 already supplies a positive unselected natural U-response for its full original Gaussian observations at fixed positive strength, uniformly in real R. It detects existing source signal and does not pay the general selected-completion or terminal-pool response. This manuscript does not claim that old unselected signal as a new Gaussian theorem; its new physical distributional comparison is the one stated in FEP12–24.

Only exact leaf/title navigation was read for the later peer338 B26–29 at fixed001942733d5887afa1094a05bf6793fb791b2a8a. Their mathematical bodies are outside this manuscript's adopted scope. The bounded source reception does not establish repository-wide or literature-wide novelty.

The fixed nearest-neighbor coefficient constant C_* is paid. A positive d_* in FEP26 is not paid by that constant, by positivity at each finite scale, by the susceptibility upper bounds, or by the decaying ordinary-FK floor. The main unresolved quantitative input in this local-score route is a growing-source thermal covariance large enough relative to the actual energy variance on one specified real-scale family.

Even such an input would presently prove the physical distributions and H responses stated here. The unchanged terminal Gaussian observer has the original intensity s_z=αw_R(z)/λ_R and sees only its actual ordinary pool and allowed information. H requires the full physical source spins. For the unselected experiment it is even under either replica's global sign flip, while U=M_1M_2/V is odd under either flip. Thus the full physical energy response is not identified with the same-observer prediction coefficient for U.

The prescribed completed density j, its actual retained mass, its dependence on both priors, integer counts and ordinary future, its affordable Lq cost, and the legal pool response remain separate. The common-q result FEP21–24 states exactly the restricted case in which projection commutes with selection, retaining both original normalizers. It supplies no rule for replacing a general j by its marginal or for using a latent-field observer in place of the legal Gaussian record.

## 8. Attribution and complete-review request

CFK owns the complete original current-to-colored-output construction and its critical/full-source passage. CCS supplies the coloring density and nonnegative-source moment calculation. SSG owns the natural physical density and original physical/current/Gaussian distinctions; BFV/WPV supply the original full colored variance/moment contracts. Their earlier actors and reviews retain their exact identities. This author's previous SSG/BFV/EIV/other review roles are not proof authorship of those sources.

LTS owns the local score, exact coin-noise budget, conditional-q response and its original sufficient thermal interfaces. GCV owns its already proved maximal projection conclusion and finite complete-graph comparison. The new arguments offered here are the explicit 81-class nearest-neighbor coercivity, the nonmaximal/common-q physical projection and source-mean identities, their moment-based physical total-variation bounds, the resulting removal of the additional vanishing-noise condition for a variance floor, and the carefully normalized restricted q selection.

These proofs use elementary finite-energy conditioning, conditional expectation, Cauchy–Schwarz and Hölder. They are analytic and have not been supported by a mathematical program, simulation, CAS or received helper. The exact source identities, actual reading ranges, prior formation, later source contacts, execution record and all old role boundaries are supplied in the accompanying ledger and immutable source closure. All 28 formulas and every unnumbered proof and limitation require the new complete nonauthor review requested separately. No verdict is prefilled. The original problem remains OPEN.

[LTS]: https://github.com/TheorySwampland/ising-model/blob/33f1a21128df788b4565e30ffba1ba7dfd3957b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-thermal-scores-and-the-original-colored-variance-gap.md
[GCV]: https://github.com/TheorySwampland/ising-model/blob/33f1a21128df788b4565e30ffba1ba7dfd3957b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/curie-weiss-gaussian-field-and-colored-variance-gap.md
