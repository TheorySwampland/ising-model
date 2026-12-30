# Seed-mean variance and the remaining cloud covariance budget

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New joint contribution by root and branch_energy_audit, prepared by branch_energy_audit. Root proposed the coverage/Efron--Stein route, the improved same-component estimate and the conditional seed-mean comparison. branch_energy_audit contributed the residual positive-part two-sided gate and checked the fixed-scale passage. Neither contributor is a non-author reviewer of this manuscript. The [complete non-author review](review-seed-mean-variance-and-cloud-covariance.md) and [source index](../input/batch44-source-index.json) record the independent reconstruction, prior precheck/upstream roles and exact canonical scope clarification.

Independent optional seeds contribute only a susceptibility-order-squared variance in the actual critical stopping kernel. The second-moment budgets for the alpha-only mean and the mean conditioned additionally on seeds are therefore equivalent. The full mass budget requires, in addition, a residual covariance positive-part budget. Neither remaining budget is established. This does not remove the original collision probability or solve the non-Gaussian conformal-limit problem.

## 1. Finite original vacuum law and notation

Let H be a finite free zero-field ferromagnetic graph with finite couplings. Sample two independent original sourceless integer currents. All components below use their full positive union support and retain isolated vertices. Let g>=0 be an observer, A a deterministic mandatory seed set, and U a deterministic optional set disjoint from A. Independently of the currents, choose S subset U by independent Bernoulli variables with parameters p_t. Write
\[
 \begin{gathered}
 M_H(T)=\sum_zg_z{\bf1}_{\{C_z\cap T\ne\varnothing\}},
 \qquad \mu_H(T)=E_H^{00}M_H(T),\\
 F(S)=\mu_H(A\cup S),\quad F_0=F(\varnothing)=\mu_H(A),
 \quad \mu=E_SF(S),\\
 K_g(H)=\operatorname{diag}(\sqrt g)G_H
                 \operatorname{diag}(\sqrt g),\quad
 \Lambda_H=\|K_g(H)\|_{\rm op},\quad
 B_g^H(t)=\sum_zg_zG_H(t,z)^2 .
 \end{gathered}
 \tag{SMV1}
\]
The letter K_g denotes a matrix, whereas the later unadorned K denotes a source component. All vertex-deleted descendants of a fixed H below are free induced graphs and use the restriction of the same observer g. The initial CK residual H_alpha in Section 5 is an edge-deleted graph with its vertices retained.

The finite Gram inequality is
\[
 0\le B_g^H(t)\le\Lambda_H .
 \tag{SMV2}
\]
For completeness, represent each spin sigma_z as a unit vector u_z in the Ising L2 space. The positive operator L=sum_z g_z u_z tensor u_z has the same nonzero spectrum as K_g(H). Then B_g^H(t)=<u_t,L u_t><=||L||. This proves SMV2 even when g_t=0; no division by an observer coefficient is used. If Lambda_H=0, the covariance diagonal implies g=0 and all quantities below vanish.

## 2. Coverage and the exact mandatory-seed baseline

For S not containing t, fixed-current coverage gives
\[
 \Delta_tF(S):=F(S\cup\{t\})-F(S)
 =E_H^{00}\!\left[g(C_t)
       {\bf1}_{\{C_t\cap(A\cup S)=\varnothing\}}\right],
 \quad 0\le\Delta_tF(S)\le B_g^H(t)\le\Lambda_H .
 \tag{SMV3}
\]
The upper bound uses singleton switching E g(C_t)=B_g^H(t).

For every fixed current partition and realized S, the sum of mass lost when each selected optional seed is individually removed counts exactly the components that have no mandatory seed and contain exactly one selected optional seed. Each such component is counted once. Thus, after averaging currents,
\[
 \sum_{t\in S}\bigl[F(S)-F(S\setminus\{t\})\bigr]
       \le F(S)-F_0 .
 \tag{SMV4}
\]
Components meeting A do not contribute to this sum. Components with two or more selected optional seeds do not contribute either. This explains why the baseline is F_0, not zero. The result is a property of coverage for each partition; it assumes no association or monotonicity property of the current measure.

Bernoulli Efron--Stein yields
\[
 \begin{aligned}
 \operatorname{Var}_S F
 &\le\sum_{t\in U}p_t(1-p_t)
            E_{S\setminus t}(\Delta_tF)^2\\
 &\le\Lambda_H\sum_{t\in U}p_tE_{S\setminus t}\Delta_tF\\
 &=\Lambda_HE_S\sum_{t\in S}
            [F(S)-F(S\setminus\{t\})]\\
 &\le\boxed{\ \Lambda_H(\mu-F_0)\ } .
 \end{aligned}
 \tag{SMV5}
\]
In the first line E_{S\setminus t} means product expectation over the other optional coordinates. To verify its constant, independently resample only coordinate t in the usual one-half independent-copy Efron--Stein sum: the two unequal Bernoulli values have total probability 2p_t(1-p_t), leaving the coefficient displayed. The second line uses (Delta_tF)^2<=Lambda_H Delta_tF and discards the factor 1-p_t only after all terms are nonnegative.

Parameters zero or one are harmless. Probability-one optional sites can be absorbed into A, and optional sites already in A can be removed before applying the formulas. For an empty optional set the variance is zero. This finite theorem concerns randomness of seeds independent of the fixed vacuum law, not randomness of the graph or a stopping record.

## 3. Same-component mass without the redundant sum over seeds

Fix deterministic T and list its distinct vertices in a fixed order. Expose each not-yet-covered seed's complete component, including zero crossing currents, and skip a seed lying in a previously exposed component. If D_i is the current induced complement, set X_i=g(C_{t_i}^{D_i}) and
m_i=E[X_i|past]=B_g^{D_i}(t_i), taking both to be zero on a skipped step.

Complete-current factorization leaves two fresh original vacuum currents on each D_i. The credited finite three-visit estimate, including repeated labels, gives
\[
 P_D^{00}(t,z,w\text{ in one component})
       \le2G_D(t,z)G_D(t,w)G_D(z,w),
 \qquad
 E[X_i^2\mid{\cal F}_{i-1}]
       \le2\Lambda_g(D_i)m_i\le2\Lambda_Hm_i .
 \tag{SMV6}
\]
The first inequality is the old HP/CK two-observer input also used in VC. The second follows by summing against g_zg_w and evaluating the quadratic form of K_g(D_i) at vector sqrt(g_z)G_Di(t_i,z). Repeated labels and isolated roots cause no extra term.

The spectral comparison here is entrywise GKS followed by a nonnegative-matrix Rayleigh bound. With zero extension of the smaller covariance, for any real vector v,
v^T K_g(D_i)v<=|v|^T K_g(D_i)|v|<=|v|^T K_g(H)|v|<=Lambda_H||v||^2.
This is not a Loewner-monotonicity assertion for Ising covariance matrices.

Each seeded component is exposed exactly once. Since sum_i X_i=M_H(T) and E sum_i m_i=mu_H(T), it follows that
\[
 {\cal S}_H(T):=
 E_H^{00}\sum_{C:\,C\cap T\ne\varnothing}g(C)^2
 =E\sum_iX_i^2
 \le\boxed{\ 2\Lambda_H\mu_H(T)\ } .
 \tag{SMV7}
\]
The fixed-current sum runs over complete positive-support components, counted once. This sharpens the older union-bound estimate 2Lambda_H sum_{t in T}B_g^H(t). No multihit domain comparison is needed for SMV7.

## 4. The exact covariance remainder and its positive part

For deterministic T, use one fixed original law P_H^{00}. For every observer root z define
\[
 \begin{gathered}
 I_z={\bf1}_{\{C_z\cap T\ne\varnothing\}},\quad
 X_z=g(C_z),\quad
 R_z=\mu_{H\setminus C_z}(T\setminus C_z),\\
 p_z=E I_z,\quad q_z=E[X_zI_z],\\
 {\cal R}_H(T)=
       \sum_zg_z\operatorname{Cov}(I_z,R_z)
             -\sum_zg_zp_zq_z .
 \end{gathered}
 \tag{SMV8}
\]
Here q_z is only this local component mass mean, not a fourth-cumulant derivative. Different roots in SMV8 do not refer to independent component samples.

By complete-component factorization, E R_z=mu_H(T)-q_z. The HM exact decomposition consequently gives
\[
 \begin{gathered}
 E_H^{00}M_H(T)^2
    =\mu_H(T)^2+{\cal S}_H(T)+{\cal R}_H(T),\\
 {\cal R}_H(T)=\operatorname{Var}_H^{00}(M_H(T))-{\cal S}_H(T),\\
 E_H^{00}M_H(T)^2
    \le\mu_H(T)^2+2\Lambda_H\mu_H(T)+{\cal R}_H(T).
 \end{gathered}
 \tag{SMV9}
\]
To check the ordered-pair accounting, the same-component contribution is sum_z g_zE[X_z I_z]=cal S_H(T); the different-component contribution is sum_z g_zE[I_zR_z]. The latter equals mu_H(T)^2+cal R_H(T). In the sequential exposure of Section 3 it also equals 2sum_iE[X_i R_i], where R_i is the conditional expected future cloud mass. Neither expression permits replacement of E[X_iR_i] by a product of expectations.

Write x^+=max(x,0) and x^-=max(-x,0). The second line of SMV9 gives cal R^-<=cal S. Combining it with SMV7 and Jensen gives the two-sided refinement
\[
 \begin{gathered}
 {\cal R}_H(T)^-\le2\Lambda_H\mu_H(T),\\
 \boxed{\quad
 \mu_H(T)^2+{\cal R}_H(T)^+
 \le E_H^{00}M_H(T)^2
 \le\mu_H(T)^2+2\Lambda_H\mu_H(T)+{\cal R}_H(T)^+ .
 \quad}
 \end{gathered}
 \tag{SMV10}
\]
If cal R>=0, the lower bound uses cal S>=0 in SMV9. If cal R<0, it is exactly Jensen. This is not a sign theorem for cal R. The unidentified contribution is its positive part; its negative part already has the displayed first-moment budget.

## 5. Conditioning the unchanged original self-source experiment

On a finite original graph Gcal, take a nonzero source f>=0. The ordered physical tuple (a,b,c,d) has mass
f_af_bf_cf_d Gcal(a,b)Gcal(c,d)/V_f^2, followed by two independent original currents with boundaries a triangle b and c triangle d. Define E4 by joining all four PHYSICAL occurrences in the full positive support and retain every repetition. Then
\[
 \widehat Q_f=Q_f(\,\cdot\mid E4),\quad
 \delta_f=Q_f(E4)=D_f/(2V_f^2),\quad
 V_f=E X_f^2,\quad D_f=3V_f^2-E X_f^4.
 \tag{SMV11}
\]
Pairs with zero correlation have zero tuple weight and require no divided current law. The positive observer g may differ from this source f.

Adopt CK's proved category-local residue lift and complete charge-zero record alpha, including queried zeros. Given alpha, its residual graph H_alpha deletes the queried edges but retains vertices. The mandatory core is A_alpha. In the all-four-coincident case it is the marked singleton even though the query set is empty. The remaining optional sites are independently activated with the CK probabilities pi_t and are independent of the fresh residual double-vacuum total support.

The resulting component K is exactly the union of residual components hitting T=A_alpha union S. This is a representation of the conditional original total-current/support law. It does not say that the restrictions of the two original sourced colors are independent vacuum currents. Independence is used conditional on alpha, not after an extra conditioning on the full K or on original color data.

Set
\[
 F_\alpha(S)=E[M_g(K)\mid\alpha,S]
              =\mu_{H_\alpha}(A_\alpha\cup S),\quad
 \mu_\alpha=E[M_g(K)\mid\alpha],\quad
 F_{\alpha,0}=\mu_{H_\alpha}(A_\alpha),\quad
 \Lambda_\alpha=\Lambda_g(H_\alpha).
 \tag{SMV12}
\]
Averaging the signed finite bound in SMV9 over the independent seeds, then applying SMV5, proves
\[
 \begin{gathered}
 \operatorname{Var}_S(F_\alpha\mid\alpha)
       \le\Lambda_\alpha(\mu_\alpha-F_{\alpha,0}),\\
 E[M_g(K)^2\mid\alpha]
 \le\mu_\alpha^2+3\Lambda_\alpha\mu_\alpha
       -\Lambda_\alpha F_{\alpha,0}
       +E_T{\cal R}_{H_\alpha}(T).
 \end{gathered}
 \tag{SMV13}
\]
The final signed term has no proved sign. It cannot simply be discarded. The negative baseline term may be discarded for an upper bound, but retaining it gives the exact mandatory-seed improvement.

Averaging SMV10 instead gives
\[
 \boxed{\quad
 \mu_\alpha^2+E_T{\cal R}_{H_\alpha}(T)^+
 \le E[M_g(K)^2\mid\alpha]
 \le\mu_\alpha^2+3\Lambda_\alpha\mu_\alpha
      -\Lambda_\alpha F_{\alpha,0}
      +E_T{\cal R}_{H_\alpha}(T)^+ .
 \quad}
 \tag{SMV14}
\]
The lower bound may additionally retain Var_S F_alpha. All statements include zero observer, empty optional set, overlapping seed components and repeated physical source marks. No inverse D_f appears inside the conditional kernel, but delta_f has not been removed from the unconditioned experiment.

## 6. Adopted actual Schwartz self-source inputs

Now use the prescribed infinite critical free nearest-neighbor state on Z3. Fix a nonzero nonnegative Schwartz function f on R3, let f_R(x)=f(x/R), and set g=f_R in the SAME original self-source experiment. Let chi_R=sum_{|x|_infinity<=R}G(x), for all sufficiently large real R.

The actual SX manuscript and its complete review, identified in Section 9, have been fetched and read in full. We adopt its proved fixed-scale source/complete-record construction, global potential and same-source mean:
\[
 \begin{gathered}
 W_R=\sum_xf_R(x)<\infty,\quad 0\le M_R:=M_{f,R}\le W_R,\quad
 D_R>0,\\
 E_{\widehat Q_R}M_R\asymp_f\chi_R,\qquad
 \sup_x\sum_z f_R(z)G(x-z)\le C_f\chi_R,\\
 \Lambda_{\alpha,R,n}\le L_R:=C_\Lambda\chi_R
 \quad\hbox{uniformly in the finite outer box and alpha}.
 \end{gathered}
 \tag{SMV15}
\]
The last bound is weighted Schur and GKS applied to SX13/SX21. The upper mean in SX3 is the only part of the two-sided mean used in the variance bounds here.

SX proves these statements for the original noncompact same-source law by a countable mixture of finite physical tuples, not a current with an infinite parity source set. It retains repeated labels and the exact joined normalizer D_R/(2V_R^2). Its SX7 positive-cone input and its primary-source depth are inherited through that manuscript, not independently re-audited here. The numerical calibration in HM and the BA/BC sign calibration are not inputs to any result in this note.

At fixed R, SX's full marked-category law converges in total variation along true free outer boxes with source coefficients restricted to those boxes. The compatible CK residue lift preserves that convergence on its countable extended finite records. The set K is finite almost surely, while its physical source locations are allowed anywhere in Z3. No selected radii are introduced.

## 7. Fixed-R conditional means and residual moments

Hold R fixed throughout this section. On the common countable record space let P_n and P be the finite and limiting actual extended laws. On a fixed complete finite K-category/residue record, alpha and the activated seed set S are determined. For a positive-probability limiting cell (alpha=a,S=s), write
\[
 \begin{split}
 p_n(a,s)&=P_n(\alpha=a,S=s),\\
 u_n(a,s)&=E_n[M_{R,n}{\bf1}_{\{\alpha=a,S=s\}}],\\
 p_n(a,s)&\longrightarrow p(a,s)>0,\qquad
 u_n(a,s)\longrightarrow u(a,s),\\
 F_{\alpha,n}(s)&=\frac{u_n(a,s)}{p_n(a,s)}
             \longrightarrow\frac{u(a,s)}{p(a,s)}
             =F_\alpha(s).
 \end{split}
 \tag{SMV16}
\]
Indeed TV gives convergence of each event probability. The masses are bounded by W_R and converge on each fixed complete record; finite-record truncation gives convergence of the numerators. The alpha-only conditional mean is the same quotient construction with the S coordinate summed out. Values on zero-probability cells are immaterial.

The optional set is finite on each alpha. Its Bernoulli parameters depend only on its queried edges and are unchanged once the outer box contains that finite record and its neighborhood. Finite critical couplings give pi_t<1, so the empty optional configuration has positive probability conditional on each admissible alpha. Thus F_{alpha,0} also has the stated quotient limit. Probability-zero optional coordinates can be omitted.

All conditional means lie in [0,W_R]. First restricting to finitely many alpha or (alpha,S) cells, then using TV to bound the remaining probability, proves convergence of their squared averages and conditional seed variances. This uses a deterministic bound at fixed R, not a claimed convergence rate uniform in R.

For completeness, Lambda_{alpha,n} also has a pointwise limit on a fixed alpha. Its residual graph is the original lattice minus a fixed finite set of queried edges. The free covariance kernels converge pointwise along the outer boxes. With zero extension, their weighted matrices converge in Hilbert--Schmidt norm by domination with 4f_R(z)f_R(w), whose double sum is finite. Source/observer restriction to the boxes is handled by the same domination. Hence the operator norms converge to Lambda_{alpha,R}<=L_R. Keeping just the deterministic L_R would already suffice for the averaged budget.

The residual component statistic needed for SMV14 is also determined within the complete record:
\[
 Z_{{\rm same},R}
   =\sum_{C:\,C\cap T\ne\varnothing}
                   \left(\sum_{z\in C}f_R(z)\right)^2,
 \qquad 0\le Z_{{\rm same},R}\le M_R^2\le W_R^2.
 \tag{SMV17}
\]
**The C in SMV17 are the components of the edge-deleted residual graph H_alpha after ALL queried edges have been removed, including queried zeros. They are not the original unique E4 collision component K.** The complete K record is only the input from which this residual partition is recovered. Replacing that partition by K alone would incorrectly set Z_same=M_R^2 and cal R=-F_alpha(T)^2; it would invalidate the single-component/exploration estimate SMV7 and cannot establish the desired budget. Every seeded residual component lies entirely in K; it cannot continue outside because the original crossing counts are zero. Deleting the queried edges from the recorded support therefore recovers exactly these components. Their partition and weights converge on each fixed record. This argument uses total-current categories, never the identity of the two original colors.

Conditional quotients for M_R^2 and Z_same give the limiting actual functional
\[
 {\cal R}_{\alpha,R}(T)
 :=E[M_R^2\mid\alpha,T]
       -F_\alpha(T)^2
       -E[Z_{{\rm same},R}\mid\alpha,T],
 \qquad |{\cal R}_{\alpha,R}(T)|\le W_R^2 .
 \tag{SMV18}
\]
In SMV18 the notation F_alpha(T) abbreviates F_alpha(T minus A_alpha). The bound follows also by writing the first and third terms as the conditional mean of M_R^2-Z_same, lying in [0,W_R^2]. In every finite box this is exactly SMV8's covariance functional, not a newly chosen remainder. At infinite volume SMV18 supplies its actual realization directly from bounded records; no new simultaneous infinite observer-root covariance identity is required.

Its positive part and all conditional mean squares pass through the fixed-R limit by the same bounded finite-cell argument. The finite seed-variance inequality and SMV13--SMV14 therefore hold for these limiting conditional functions on every positive-probability alpha. This is not an assumption of an independently sampled infinite exterior vacuum kernel. Only after these constructions and inequalities are obtained is R sent to infinity.

## 8. Two separate unclosed susceptibility-scale budgets

Define averages under the unchanged actual extended Qhat_R law:
\[
 \begin{gathered}
 {\cal M}_R=E_\alpha\mu_{\alpha,R}^2,\qquad
 {\cal J}_R=E_{\alpha,T}F_{\alpha,R}(T)^2,\qquad
 {\cal C}_R=E_{\alpha,T}{\cal R}_{\alpha,R}(T)^+,\\
 {\cal J}_R-{\cal M}_R
   =E_\alpha\operatorname{Var}_T(F_{\alpha,R}\mid\alpha),\\
 0\le{\cal J}_R-{\cal M}_R
 \le E_\alpha\Lambda_{\alpha,R}
           (\mu_{\alpha,R}-F_{\alpha,0,R})
 \le L_RE_{\widehat Q_R}M_R
 \le C_f\chi_R^2 .
 \end{gathered}
 \tag{SMV19}
\]
Thus the uniform budgets cal M_R=O_f(chi_R^2) and cal J_R=O_f(chi_R^2) are equivalent, over all sufficiently large real R or any fixed deterministic subsequence. Neither follows just from the bounded difference. They concern conditional means, not the full random mass.

Averaging SMV14 and using SX's upper mean gives
\[
 \boxed{\quad
 {\cal M}_R+{\cal C}_R
 \le E_{\widehat Q_R}M_R^2
 \le{\cal M}_R+{\cal C}_R+3L_RE_{\widehat Q_R}M_R
 \le{\cal M}_R+{\cal C}_R+C'_f\chi_R^2 .
 \quad}
 \tag{SMV20}
\]
Consequently the original second-moment budget holds if and only if BOTH cal M_R and cal C_R are O_f(chi_R^2); cal J_R may replace cal M_R. Necessity follows from the lower bound and nonnegativity of both terms. Sufficiency follows from the upper bound. The negative part of cal R has the automatic averaged bound 2L_R E M_R, but no analogous bound on its positive part has been established.

This result removes optional-seed variance as an additional susceptibility-scale obstruction. It does not control variation of the mean across stopping records alpha or intrinsic residual-current covariance. An inequality cal R_H(T)<=0 for every finite graph would be sufficient to remove the latter obstruction, but is not assumed or proved. General multihit deletion monotonicity, HM12 and the old averaged B sign remain open in their stated scopes.

A future proof of both remaining budgets, with SX's mean and odd-mass comparison, would yield a positive conditional mass/total-odd quantile. The unconditioned original experiment still multiplies that probability by delta_R. No native individual-current mass/capacity result, scale-uniform positive Binder amplitude, field mixed-moment convergence, fixed power normalization or conformal/OS limit follows here.

## 9. Exact sources, reading depth and contribution boundary

The source identities below are actual immutable repository objects, fetched and hash-checked in this task. SX and its review were additionally fetched by their paths at the actually published research commit 4bfe526073b4ebd0e62311300de114f03e05a41a, and both complete byte strings matched the objects in the table. HM is bound here by its actual immutable canonical/review objects; no future HM or SMV publication commit is presumed.

| Input and path | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| SX: work/schwartz-self-source-mass-budget.md | 037aa29e1b389c023648ee979052c218202579df | 23559 / 295 | f6e73ec51864c476da38e4ecebfd0e9b6f6e7d1153d4b43567c47463be198cff |
| SX_review: work/review-schwartz-self-source-mass-budget.md | 47d01ef2a14a033525ad54acef5d88420285987a | 29917 / 250 | 130e8969d2170e342987f23561b12f861d7eacdab696fad41f4014f1f8dec7f0 |
| HM: work/vacuum-multihit-deletion.md | 683f139532c1516043f5971380bff6611a320553 | 13510 / 159 | d0dc44c2c0cfc4928406f53b726c2054c8c031a828a317f2927e67315895567a |
| HM_review: work/review-vacuum-multihit-deletion.md | 85be7815435b0b79a3930f2ca4b44de5c4bc43dd | 28297 / 186 | e8ecb413199779f05b9a369d2c9f67483e28bebc01ba9faab83223e482f74666 |
| VC: work/predictable-vacuum-seed-cost.md | efe7657d54822b4c6b62abf35a541e13fc6df355 | 21238 / 240 | b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd |
| CK: work/same-source-stopping-core-cloud.md | e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6 | 35663 / 352 | 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7 |

SX's entire 295-line canonical and its entire 250-line complete review were freshly read. The mean, potential, countable noncompact-source passage and category-local record statements adopted above are SX3, SX13, SX21 and Section 7. The published [SX manuscript](https://github.com/TheorySwampland/ising-model/blob/4bfe526073b4ebd0e62311300de114f03e05a41a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-self-source-mass-budget.md) and its [complete review](https://github.com/TheorySwampland/ising-model/blob/4bfe526073b4ebd0e62311300de114f03e05a41a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-schwartz-self-source-mass-budget.md) are the exact adopted versions. Reading the review is a scope cross-check, not a replacement for the manuscript's proof. Its earlier FM/SC/MQ/SG primary audit depth is inherited exactly as recorded there; no new external primary-paper audit is claimed.

HM's entire 159-line canonical and entire 186-line final review were freshly read. The exact HM8--HM12 same/different-component identity is reconstructed above. The reviewer's additional K4 scope observation is retained: those earlier calibration cases already fell under singleton GKS or the root/target-incident comparisons. No general deletion theorem is inferred from that numerical list. branch_energy_audit authored HM, CK and VC and does not count these rereads as independent reviews of its own work.

For VC the present fresh reading covered lines 1--163, including the complete finite exploration, one-component bound and the actual conditional kernel application. For CK it covered lines 1--38 and 81--160, including the original physical-mark law, full stopping record, all-coincident correction and independent seed/total-support distinction. Their previously read complete mathematical constructions and separate review history are retained, not declared new full audits here. The old nontrivial three-visit input is credited through CK/VC; it is not silently replaced by an association argument.

Root originated the seed-mean variance proposal and its finite signed bound. branch_energy_audit reconstructed it, supplied the positive-part two-sided formulation SMV10/SMV14/SMV20, and prepared the integrated argument. The preceding 9190-byte verification text was actually preserved unchanged as Git blob 7ddb9bff64af47b3bdd5179579672898bbf11b48, SHA-256 91acf0d9cc7bb9dad8f944d8692562c457d8084714228bba048054ac66206e4a; its historical conditional discussion of then-pending SX was not rewritten. This new manuscript instead adopts the actual final SX objects and the separately read published pin identified above. After these finite formulas were derived, frontier_intake independently checked them and the bounded conditional-mean passage before receiving this complete manuscript. That after-derived precheck was not the origin of the proposal and is not a complete manuscript review. Its earlier scalar/Gram contribution to CK remains credited through CK. Root also requested the explicit critical partition clarification next to SMV17; root is a coauthor, not an independent reviewer.

At the historical author freeze the complete integrated manuscript was in memory and had not been independently reviewed or remotely preserved. Its complete raw was subsequently stored as actual Git blob942b2747178672ae296bc70142f21ffdcd18d336 (25,647 bytes /320 LF, SHA-256 67af421f2e11f8d52cbc4572097fec7d5abc32af02eef2b1b038d9a023cea094), with whole-object readback completed at 06:39:07 UTC. This canonical changes three paragraphs: role/navigation, the explicit vertex-descendant versus initial edge-deletion scope, and storage history. All twenty mathematical displays and SMV1--SMV20 remain byte-identical; no new mathematical result is added. The exact reversible map and complete review are recorded separately. No additional numerical experiment, finite-graph search, current-count truncation or external search is a proof input. No previous frozen manuscript or other unit is modified. Later actual path publication and readback are separate from immutable-object preservation. Both remaining uniform budgets and the original problem remain open.
