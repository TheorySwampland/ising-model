# A source-localized sparse-bond lower bound for the physical fourth defect

**Source qualification.** The original CJN-based Hessian argument below has an unresolved source-proof gap. The [CJN-free current repair](cjn-free-response-repair.md) establishes the finite sparse-response bound with the same constant 16 without that input; it does not establish arbitrary defect domination along weakening paths. See the [source reassessment](reassessment-2026-10-04.md).

Research date: 2026-10-04. This is a separate response route alongside the positive harmonic-cut expansion. The dilution method is explicitly attributed to Liu--Panis--Slade, arXiv:2405.17353v2, Appendix B, which proves a translation-invariant torus inequality. Here the construction is written for arbitrary finite free graphs, an inhomogeneous nonnegative source, and a selected set of actual bonds. Camia--Jiang--Newman's published Ursell monotonicity supplies a short Hessian estimate. No lower bound on the required critical local energy response is proved.

The principal distinction from the earlier origin expansions is that the bound below holds for EVERY dilution probability p in [0,1], with a controlled quadratic remainder. It is not a Taylor approximation to the overlap-channel contrast, and that channel's proposed quadratic minorant is not established by this result.

## 1. Original model, selected bonds and stated inputs

Let H be any finite simple graph carrying the free, zero-field, ferromagnetic Ising law with finite couplings K_e>=0. Fix a nonzero nonnegative source w and define

\[
 M=\sum_xw_x\sigma_x,\quad V=E M^2>0,\quad
 D_4=3V^2-E M^4,\quad F_i=E[M\sigma_i],\quad G_{ij}=E[\sigma_i\sigma_j].
 \tag{1}
\]

Choose a set E_* of original edges and deterministic weakening amplitudes a_e with 0<=a_e<=K_e, setting a_e=0 on other edges. Thus no new long-range interaction is introduced. Let D contain their endpoints; the source can extend outside D. Put

\[
 C=(G_{ij}^2)_{i,j\in D},\quad B=\|C\|_{op},\quad
 A=\sum_{i\in D}F_i^4,\quad
 k_* =\max_{i\in D}\sum_{e\ni i}a_e.
 \tag{2}
\]

The symbol k_* is a weighted incident-bond sum, not a critical exponent or the earlier boundary information quotient. If all amplitudes vanish, the response part below is zero. All nontrivial normalized formulas assume A k_*>0.

For e={i,j} write B_e=\sigma_i\sigma_j and define its original-law energy response

\[
 Q_e=\operatorname{Cov}(M^2,B_e)=\partial_{K_e} V,\qquad
 0\le Q_e\le2F_iF_j.
 \tag{3}
\]

The first inequality follows by nonnegative source contraction of GKS; the second is the finite fourth-Ursell/Lebowitz sign. The source weights and normalization are held fixed in this derivative.

The current input is the SAME marked sourced-plus-sourceless component law q_H(S) used in the preceding deletion work. Its finite first/two-visit formulas and deletion identity give

\[
 q_H(i\in S)=F_i^2/V,\qquad
 q_H(i,j\in S)\le2G_{ij}F_iF_j/V,
 \qquad E_{q_H}(V-V^S)=D_4/(2V).
 \tag{4}
\]

V^S is recomputed on the free induced graph H minus S, with surviving original source weights. The source-pair mixture retains repeated marks, so (4) covers repeated labels; the diagonal two-visit expression is an upper bound. These follow from the finite switching and component factorizations in Aizenman--Duminil-Copin, arXiv:1912.07973v4, Appendix A, especially (A.7), (A.10)--(A.11), and the fourth-Ursell identity (3.11). Their four-dimensional limiting theorem is not invoked.

The other external input is Camia--Jiang--Newman, arXiv:2207.12247v2, Theorem 1 (7): -u_4 is increasing in every ferromagnetic coupling, including repeated arguments. It is already identified in `ursell-monotonicity-domain-control.md`. Its general combinatorial proof is cited, not independently certified by the finite tests below.

## 2. A four-chain bound for the coupling Hessian

For e={i,j} and f={k,l}, define two symmetric, nonnegative edge-pair kernels

\[
 P_{ef}=F_iF_kG_{jl}+F_iF_lG_{jk}+F_jF_kG_{il}+F_jF_lG_{ik},
 \qquad
 R_{ef}=\sum_{x\in e,\,y\in f}F_xG_{xy}F_y.
 \tag{5}
\]

The R in (5) is NOT the source/bubble ratio used later. The definitions sum labelled endpoints and remain correct when edges share a vertex.

**Lemma 1.** At every zero-field coupling vector bounded above by the original K,

\[
 \partial_{K_f}\partial_{K_e}V
 =\kappa(M^2,B_e,B_f)\le2P_{ef},
 \tag{6}
\]

where the right side may be evaluated at the original K. On the diagonal there is the sharper sign

\[
 \boxed{\partial_{K_e}^2V=-2G_{ij}Q_e\le0.}
 \tag{7}
\]

**Proof.** Q_e=u_4(M,M,\sigma_i,\sigma_j)+2F_iF_j. CJN and w>=0 give a nonpositive coupling derivative of the first term. Moreover

\[
 0\le\partial_{K_f}F_i
 =\operatorname{Cov}(M\sigma_i,\sigma_k\sigma_l)
 \le F_kG_{il}+F_lG_{ik}
\]

by GKS and the fourth-Ursell sign. Differentiating 2F_iF_j proves (6) with all quantities at the current couplings. GKS then bounds each nonnegative two-point factor by its original value. For (7), expand the third cumulant and use B_e^2=1; it is exactly -2(E B_e)Cov(M^2,B_e). This proof makes no assertion that all mixed Hessian entries are nonpositive. QED.

Compared with the six-spin tree bound used in Appendix B of Liu--Panis--Slade, the extra CJN input gives a factor-two smaller source-summed four-chain bound. The use of an additional theorem is explicit; no claim to a new general Ursell monotonicity theorem is made.

## 3. Complete finite-probability dilution, including the isolated source term

Let eta_e(S)=1 if S meets either endpoint of e. Independently select each e with probability p_e in [0,1], using indicators xi_e. Conditional on S and xi, set

\[
 K_e(\theta)=K_e-(1-\theta)a_e\eta_e(S)\xi_e,\qquad0\le\theta\le1.
 \tag{8}
\]

All couplings stay ferromagnetic. Let V_theta be the variance of the ORIGINAL source on the original vertex set with these couplings. In particular no source spin is discarded in V_0. Turning off ALL edges incident to S instead yields V^S+sum_(i in S) w_i^2; comparison of couplings therefore implies

\[
 V-V^S\ge V_1-V_0+\sum_{i\in S}w_i^2.
 \tag{9}
\]

The fundamental theorem of calculus, with the derivative expanded about theta=1, gives the exact identity

\[
 V_1-V_0=V'_1-\int_0^1\theta V''_\theta\,d\theta.
 \tag{10}
\]

Drop the nonpositive SAME-edge terms of V'' using (7), and bound each remaining ordered pair with (6). Since integral_0^1 theta dtheta=1/2, (10) is bounded below by

\[
 \sum_e a_e\eta_e\xi_e Q_e
 -\sum_{e\ne f}a_ea_f\eta_e\eta_f\xi_e\xi_f P_{ef}.
 \tag{11}
\]

This step, rather than a formal truncation at the origin, is what controls the whole remainder. All sums over e!=f here and below are ORDERED.

Write pi_e=E_q eta_e and pi_ef=E_q eta_e eta_f. Averaging (9)--(11), using E xi_e xi_f=p_ep_f for e!=f, and multiplying by 2V gives

\[
 \boxed{D_4\ge D_{site}
 +2V\sum_e p_ea_e\pi_e Q_e
 -2V\sum_{e\ne f}p_ep_fa_ea_f\pi_{ef}P_{ef},}
 \qquad D_{site}=2\sum_iw_i^2F_i^2.
 \tag{12}
\]

This stronger version retains exact cluster incidence probabilities. The original law q does not change along (8). It is sampled before, and independently of, the fresh spin calculations of V_theta.

Equation (4) implies V pi_e>=max(F_i^2,F_j^2), and the union bound over four labelled choices implies V pi_ef<=2R_ef. Substituting with the correct signs proves a lower certificate using ONLY original spin correlations:

\[
 \boxed{D_4\ge D_{site}
 +2\sum_e p_ea_e\max(F_i^2,F_j^2)Q_e
 -4\sum_{e\ne f}p_ep_fa_ea_fP_{ef}R_{ef}.}
 \tag{13}
\]

Every p_e in [0,1] is allowed. The isolated-source term is exact for independent spins. A source supported at a single site has M^2 constant, Q_e=0, and D_site=D_4; the response part is then necessarily zero. There is no claimed universal positive bond efficiency for arbitrary sources.

## 4. Compression to the actual overlap bubble norm

Let r_i=F_i^2 on D, and let A_a be the symmetric adjacency matrix with entries a_{ij}. Its row sums d_i are at most k_*, and ||A_a||<=k_* by the symmetric row-sum bound. In this section A_a denotes a matrix, whereas the scalar A in (2) equals ||r||_2^2.

By four-term Cauchy--Schwarz,

\[
 \sum_{e,f}a_ea_fR_{ef}^2
 \le4(dr)^T C(dr)\le4k_*^2BA,
\]
\[
 \sum_{e,f}a_ea_fP_{ef}^2
 \le4(A_a r)^T C(A_a r)\le4k_*^2BA.
 \tag{14}
\]

For the second identity, an endpoint x in e carries F_(other endpoint)^2; summing incident a_e gives (A_a r)_x. The first has F_x^2 and gives d_xr_x. C is PSD as the covariance of an independent-replica overlap, so both quadratic bounds use its actual operator norm. Applying PR<=(P^2+R^2)/2 and allowing the omitted diagonal e=f now yields

\[
 \sum_{e\ne f}a_ea_fP_{ef}R_{ef}\le4k_*^2BA.
 \tag{15}
\]

Define the weighted bond response

\[
 \mathcal E=\sum_{e=ij}a_e\max(F_i^2,F_j^2)Q_e.
 \tag{16}
\]

For uniform p_e=p, (13)--(15) prove the all-finite-graph theorem

\[
 \boxed{D_4\ge D_{site}+2p\mathcal E-16p^2 k_*^2BA
 \quad\text{for EVERY }0\le p\le1.}
 \tag{17}
\]

No translation invariance, boundary-law approximation, Gaussian tangent, source-current independence assumption, or asymptotic Taylor remainder appears in (17). The auxiliary p is a BOND-SELECTION probability. It is neither the binary observation reliability q nor a spatial smoothing scale.

With a_e=K_e on a translation-invariant nearest-neighbor torus and w_i=1, F_i=chi, V=n chi, k_*=2d beta, A=n chi^4 and E=n beta chi^2 partial_beta chi. Dividing (17) by n yields the structure of Liu--Panis--Slade (B.3), with quadratic constant 16 rather than 32 due to the added CJN estimate, and the retained term 2chi^2. This is a finite check of normalization; no d>4 torus limit is transferred to d=3 or to free observation windows.

## 5. Optimization, derandomization and the remaining critical premise

Let Q_*=16k_*^2BA. If Q_*>0, choose p=min(1,E/Q_*). Then

\[
 D_4\ge D_{site}+
 \begin{cases}\mathcal E^2/Q_*,&\mathcal E\le Q_*,\\
 2\mathcal E-Q_*,&\mathcal E>Q_*.
 \end{cases}
 \tag{18}
\]

The uncompressed certificate (13) is multi-affine in the p_e: its error has no p_e^2 term. It can therefore be rounded deterministically without decreasing its value. Holding the other coordinates fixed, replace p_e by whichever endpoint 0 or 1 gives a larger value. After each of the finitely many coordinates is treated, the resulting fixed set of selected bonds has certificate at least as good as the initial random profile. This is conditional-expectation rounding, not an assertion that the global optimum is efficiently computable or that the actual physical defect changes with the profile. The required inputs G,F,Q are still correlations of the original model.

To spell out the conditional continuum consequence, put

\[
 R_{src}=A/(BV^2),\qquad\gamma=\mathcal E/(k_*A)\in[0,2].
\]

The upper bound on gamma follows from Q_e<=2F_iF_j and max(F_i^2,F_j^2)F_iF_j<=F_i^4+F_j^4. When the optimizer is interior, (18) gives

\[
 \boxed{\frac{D_4}{V^2}\ge\frac{D_{site}}{V^2}
                    +\frac{\gamma^2R_{src}}{16}.}
 \tag{19}
\]

On selected critical scales where B_N grows, k_* is a fixed positive constant for a uniform local weakening, so the optimizer is eventually interior. A positive source ratio R_src,N>=r_0 together with gamma_N>=gamma_0>0 would prove a nonzero fourth defect. Equivalently, a hypothetical delta_N=D_4/(2V^2)->0 sequence with that source ratio must satisfy

\[
 \boxed{\gamma_N\le\sqrt{32\delta_N/R_{src,N}}\longrightarrow0.}
 \tag{20}
\]

The preceding conditional smooth Coulomb source has R_src bounded away from zero. Equation (20) gives a necessary SUPPRESSION OF ORIGINAL-LAW LOCAL ENERGY RESPONSE on such a vanishing-defect candidate, with no random-deleted trace in the quantity being tested. It does not contradict that branch: no lower bound on gamma_N is proved. In particular Gaussian convergence for smooth linear fields does not control an unrenormalized nearest-neighbor bond insertion, and the coefficients of the normalization must be held fixed in a thermal derivative.

This local energy estimate is now a separate concrete route alongside marked-parity electrical contact and deleted-boundary screening. The theorem does not establish the earlier channel-contrast minorant, a positive critical defect, pure-power normalization, unique full spin-field convergence, or special conformal covariance.

## Evidence

The standalone checker independently enumerates original/deleted spin laws and the marked double-current support/parity law. It checks the exact Hessian, its repeated-edge sign, incidence bounds, both minorants, the bubble compression with rational norm upper bounds, deterministic rounding, and actual finite attenuation to rational endpoint couplings. To avoid transcendental acceptance tests it uses a_e=tanh(K_e)/2<=K_e. The finite attenuation endpoint has tanh(K_e-new K_e)=tanh(K_e)/2, so its true amplitude is at least a_e and GKS gives the stated comparison. No numerical integral or rounded eigenvalue is used. General conclusions depend on the written proof and attributed primary inequalities; finite cases do not certify those external theorems or the unresolved critical response premise.
