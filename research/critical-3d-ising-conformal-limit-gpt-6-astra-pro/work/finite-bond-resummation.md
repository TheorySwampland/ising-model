# Exact finite bond response and a raw-defect square budget

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. Exact one-edge Gibbs reweighting and the algebraic D4(V) parabola remain valid; their monotone lower/square-budget conclusion needs the disputed input. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`RAW_MONOTONICITY`).

Research date: 2026-10-04. This note strengthens the finite dilution certificate by summing a single bond exactly and proves a separate square budget for successive bond changes. All conclusions here concern finite, free, zero-field ferromagnetic pair-interaction models with a fixed nonnegative source. No positive critical energy-response bound is established.

## 1. Finite conventions and attributed dependencies

Let H be a finite simple graph with 0<=K_e<infinity. Fix w_i>=0, M=sum_i w_i sigma_i, and retain these weights while changing couplings. Put

\[
 V=E M^2>0,\quad D_4=3V^2-E M^4,\quad
 F_i=E[M\sigma_i],\quad G_{ij}=E[\sigma_i\sigma_j],
 \quad Q_e=\operatorname{Cov}(M^2,\sigma_i\sigma_j)=\partial_{K_e}V
 \tag{1}
\]

for e={i,j}. All derivatives refer to the UNNORMALIZED fixed source; they do not differentiate a variance-dependent source normalization. Finite GKS and the fourth-Ursell sign imply 0<=Q_e<=2F_iF_j.

The one external derivative input is Camia--Jiang--Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Theorem 1 (7). It proves monotonicity of the correctly signed zero-field Ursell functions under nonnegative pair-coupling changes, including repeated labels. Contracting its fourth-order conclusion with w>=0 gives partial_(K_e) D_4>=0. The general CJN theorem is cited, not claimed newly proved or certified by these finite checks.

The sparse strategy below uses the finite source-current first/two-visit and deletion identities from Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (3.11), Appendix A (A.7), (A.10)--(A.11). The dilution strategy was motivated by Liu--Panis--Slade, [arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2), Appendix B. The source-localized free-graph reduction is rederived in the restored `sparse-bond-response.md`. No high-dimensional torus or four-dimensional scaling theorem is applied to three dimensions.

## 2. Exact one-bond weakening

For 0<=a_e<=K_e lower only K_e to K_e-a_e and keep every vertex and source coefficient. Write r_e=tanh(a_e), g_e=G_ij, and let

\[
 L_e(a_e)=V(K)-V(K-a_e\mathbf1_e).
\]

**Theorem 1.** The complete finite difference is

\[
 \boxed{L_e(a_e)=\frac{r_e}{1-r_e g_e}\,Q_e.}
 \tag{2}
\]

If all original K_e<=K_max<infinity, then

\[
 \boxed{a_eQ_e\le L_e(a_e)
 \le\frac{a_eQ_e}{1-\tanh K_{\max}}.}
 \tag{3}
\]

The zero-amplitude and zero-response cases have value zero; no division by Q_e is required in (2).

**Proof.** With B_e=sigma_i sigma_j in {-1,1}, the new density relative to the original law is exactly (1-r_e B_e)/(1-r_e g_e). Apply it to M^2 and subtract the result from V. The denominator is strictly positive at finite couplings. Direct third-cumulant differentiation, using B_e^2=1, gives partial_(K_e)^2 V=-2g_e Q_e<=0 all along the nonnegative coupling segment. Thus integrating Q_e from K_e-a_e to K_e gives L_e>=a_e Q_e(K). Finally r_e<=a_e and g_e<=1 imply the upper bound in (3). QED.

This is an algebraic finite-difference identity, not a Taylor approximation. In particular complete single-bond removal gives L_e(K_e)=tanh(K_e)Q_e/[1-tanh(K_e)G_ij]. The exact resummation can improve a constant, but (3) shows that at a fixed bounded coupling it cannot turn a vanishing normalized first response into a nonvanishing one.

## 3. Raw fourth-defect convexity as a function of one-bond variance

Fix the other couplings, and vary K_e over a nonnegative interval. The conditional spin laws given B_e=+1 and B_e=-1 do not depend on K_e. Therefore both V and m_4=E M^4 are affine functions of g_e=E B_e. Also dg_e/dK_e=1-g_e^2>0.

If Q_e is nonzero at one point, the affine slope of V in g_e is strictly positive and fixed. Eliminating g_e then gives

\[
 \boxed{D_4(V)=3V^2-bV-c,\qquad\frac{d^2D_4}{dV^2}=6,}
 \tag{4}
\]

where b,c are constants along this one-bond family. Let - and + denote the lower and higher couplings and let Delta V=V_+-V_->=0. Equation (4) yields

\[
 D_{4,+}-D_{4,-}=3(\Delta V)^2+
      \frac{(\partial_{K_e}D_4)_-}{(Q_e)_-}\Delta V.
 \tag{5}
\]

CJN makes the final term nonnegative. If Q_e is identically zero, Delta V=0 and the same inequality follows directly from CJN. Consequently, for every such finite change,

\[
 \boxed{D_{4,+}-D_{4,-}\ge3(V_+-V_-)^2,\qquad
 (\partial_{K_e}D_4)_+\ge6(V_+-V_-)(Q_e)_+.}
 \tag{6}
\]

The second assertion follows because the derivative of the parabola in (4) increases by 6 Delta V, and its derivative at the lower end is nonnegative. It is trivial when Q_e=0. These statements use the RAW defect, not D_4/(2V^2), which is not monotone in general.

For any finite sequence of one-edge weakenings, possibly in an adaptively selected order, apply (6) pathwise and telescope. Keeping source weights and vertices fixed,

\[
 \boxed{3\sum_{j=1}^m(V_{j-1}-V_j)^2
       \le D_{4,0}-D_{4,m}\le D_{4,0}.}
 \tag{7}
\]

This bounds the square sum of the actual step responses, not the square of their sum. It supplies no uniform positive lower bound on any response. It is a consequence of the explicit two-value edge algebra plus the attributed CJN monotonicity, not a new claim of general Ursell monotonicity. Vertex deletion requires separately accounting for removed source coefficients and is not conflated with (7).

## 4. Simultaneous finite losses with the same mixed-bond penalty

Choose amplitudes 0<=a_e<=K_e on a set of original edges, zero on all others. For e={i,j}, f={k,l}, define original-law quantities

\[
 P_{ef}=F_iF_kG_{jl}+F_iF_lG_{jk}+F_jF_kG_{il}+F_jF_lG_{ik},
 \qquad R_{ef}=\sum_{x\in e,y\in f}F_xG_{xy}F_y.
 \tag{8}
\]

Labels are retained when edges share an endpoint. The rechecked Hessian bound is partial_e partial_f V<=2P_ef at EVERY smaller ferromagnetic coupling vector, with P evaluated at the original vector. Indeed Q_e=u_4(M,M,i,j)+2F_iF_j; CJN controls the first derivative term and the four-point sign bounds partial_f F_i by F_kG_il+F_lG_ik. GKS then increases these nonnegative two-point factors to their original values.

For a selected edge set J, order its members and weaken them successively. The one-edge loss at step e differs from its loss at the original coupling vector by a sum of mixed derivative rectangle integrals, each at most 2a_e a_f P_ef for a preceding edge f. Hence

\[
 \boxed{V(K)-V(K-\sum_{e\in J}a_e\mathbf1_e)
 \ge\sum_{e\in J}L_e(a_e)
       -\sum_{e\ne f\in J}a_ea_fP_{ef}.}
 \tag{9}
\]

The last sum is ORDERED; each unordered pair contributes twice. Rectangle integration is finite and exact before the Hessian upper bound; no unknown higher-order remainder occurs. This improves the restored linear term sum a_e Q_e to sum L_e, without changing the mixed penalty.

## 5. The strengthened source-current dilution certificate

Draw the original marked sourced-plus-sourceless component S, independently of the fresh spins used for changing couplings. Write eta_e=1 if S meets an endpoint of e, pi_e=E eta_e, pi_ef=E eta_e eta_f. Independently select edges with probabilities p_e in [0,1]. Turning off ALL S-incident edges leaves the induced-complement variance V^S plus independent removed spins of total variance sum_(i in S)w_i^2. GKS, (9), and E_q(V-V^S)=D_4/(2V) therefore give

\[
 \boxed{D_4\ge D_{site}+2V\sum_e p_e\pi_e L_e
 -2V\sum_{e\ne f}p_ep_f a_ea_f\pi_{ef}P_{ef},
 \quad D_{site}=2\sum_iw_i^2F_i^2.}
 \tag{10}
\]

The finite one/two-visit formulas give V pi_e>=max(F_i^2,F_j^2) and V pi_ef<=2R_ef. Thus

\[
 \boxed{D_4\ge D_{site}+2\sum_{e=ij}p_e\max(F_i^2,F_j^2)L_e
 -4\sum_{e\ne f}p_ep_f a_ea_fP_{ef}R_{ef}.}
 \tag{11}
\]

Each bound is at least its restored first-derivative counterpart with the same amplitudes and selectors. It is multi-affine in the selectors, so the same coordinate endpoint-rounding argument applies; it need not find the global optimum.

Let D contain the selected edge endpoints, and put C=(G_ij^2)_(i,j in D), B=||C||_op, A=sum_D F_i^4, k=max_i sum_(e incident i)a_e. The four-chain compression from the restored proof can be checked directly: with r_i=F_i^2, weighted adjacency A_a and incident sums d_i,

\[
 \sum_{e,f}a_ea_fR_{ef}^2\le4(dr)^TC(dr),\qquad
 \sum_{e,f}a_ea_fP_{ef}^2\le4(A_ar)^TC(A_ar).
\]

Both quadratic forms are at most k^2BA. C is a covariance matrix, so its actual operator norm applies; no covariance-difference Loewner claim is needed. Cauchy--Schwarz yields sum_(e!=f) a_ea_f P_ef R_ef<=4k^2BA. Define

\[
 \mathcal E_{fin}=\sum_{e=ij}\max(F_i^2,F_j^2)L_e(a_e).
\]

For a common p, (11) becomes

\[
 \boxed{D_4\ge D_{site}+2p\mathcal E_{fin}-16p^2k^2BA,
       \qquad0\le p\le1.}
 \tag{12}
\]

If Qstar=16k^2BA>0, choose p=min(1,Efin/Qstar). The gain beyond D_site is Efin^2/Qstar when Efin<=Qstar, and 2Efin-Qstar otherwise. In the interior case, writing Rsrc=A/(BV^2) and gamma_fin=Efin/(kA),

\[
 \frac{D_4}{V^2}\ge\frac{D_{site}}{V^2}+\frac{\gamma_{fin}^2 R_{src}}{16}.
 \tag{13}
\]

For uniformly bounded physical couplings, (3) implies

\[
 \gamma\le\gamma_{fin}\le\gamma/(1-\tanh K_{max}),
 \quad \gamma=\frac{\sum_e a_e\max(F_i^2,F_j^2)Q_e}{kA}.
 \tag{14}
\]

Thus the missing positive critical response premise remains missing. Fixed-amplitude B->infinity sequences have an eventually interior optimizer because gamma_fin is uniformly bounded. The companion branching example shows that even diffuse sources, fixed degree/coupling, B->infinity and nondegenerate Rsrc cannot alone supply that premise; the actual cubic-lattice source geometry needs additional input.

## 6. Verification and limits of the result

The standalone checker reconstructs finite spin laws and the untruncated source-current law separately. It compares (2) to actual changed-coupling spin tables, verifies the exact parabola remainder in (5), tests (9) on all edge subsets, and checks (10)--(11) over complete selector probabilities. In rational tests it chooses r=tanh a rational and uses a_hat=r/(1-r^2)>=atanh r=a in the NEGATIVE penalties. This is a conservative rational upper bound, not an assertion that a_hat is the physical coupling or amplitude. Endpoint losses themselves are exact. Forward and reverse edge orders verify (7).

Acceptance uses integer/Fraction arithmetic. Written derivations and identified primary inputs, not finite extrapolation, support the all-size conclusions. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. The non-Gaussian, pure-power, unique conformal limit of the prescribed critical lattice remains unresolved.
