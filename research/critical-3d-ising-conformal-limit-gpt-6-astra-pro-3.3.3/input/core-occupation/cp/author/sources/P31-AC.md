# A relative-covariance clock pays articulation amplification on the original retained prefixes

Ising 3.3.1, p26_native, 2026-10-09 UTC. Complete author-stage scratch candidate, not independently reviewed. No P30, MC, TK, MV, canonical, peer or remote file is changed. This is a new combination of the fully read peer334 RB branch factorization/payment and own proper first-colour prefix measure. It pays an actual original-law mean on a specified sector, without imposing a first-colour likelihood band or changing the successful event. It does not bound the remaining core occupation.

## 1. Original law, normalization and existing proper measure

At each fixed real Gaussian radius R, retain own MC's full ordered four-mark law P_U=pi_ab tensor pi_xy, where pi_xy=w_x w_y G_0(x,y)/V, w=w_R, V=sum_xy w_x w_y G_0(x,y), and G_0 is the original critical free cubic two-point function. The original generating-pair/current law is mu; equivalently P=mu times its independent target prior pi. All repeated labels remain in these sums, while sources use symmetric difference. The original NS policy, both original currents and the original graph deletion sequence are unchanged.

Let T be the existing stop before the first query whose deletion would separate x,y, or at ordinary completion. Let sigma<=T be any existing observed-prefix stopping time, including own MC's S; sigma introduces no new future information. Write H_k for the actual remaining graph, e_k for its next predictable query, and S_{1,k} for its feasible first source. Define

\[
 r_k={g_{H_k}(S_{1,k}\triangle xy)\over g_{H_k}(S_{1,k})},
 R_{1,k}={r_k\over G_0(x,y)},\qquad
 \kappa_k={G_{H_k}(x,y)\over G_0(x,y)}.
 \tag{AC1}
\]

Before T, target feasibility and the positive finite-source ratios are those already proved in IH/KS. In particular kappa_k>0. Kappa_0=1 and kappa is nonincreasing along every actual deletion record. If the next query is observed, kappa_{k+1} is determined already by the pre-query graph and e_k, because deletion of that edge does not depend on its parity answer. Set Delta kappa_k=kappa_k−kappa_{k+1}>=0. At absorption no further query is counted.

Own IH and MC give a proper finite first-colour measure N_1 on the T-observation, with

\[
 {dN_1|_{\mathcal F_{k\wedge T}}\over dP|_{\mathcal F_{k\wedge T}}}
   =R_{1,k\wedge T},\qquad
 N_1(1)=c=3-2\delta,\qquad
 (N_1)_U=\Gamma={r_0\over G_0(x,y)}P_U.
 \tag{AC2}
\]

These are proper stopped densities with total mass paid by KS and fixed-source terminal uniform integrability, not a claim inferred from an unnormalized local martingale. They restrict to every sigma<=T. Consequently, for any nonnegative genuinely pre-query score a_k,

\[
 E_P\sum_{k<\sigma}R_{1,k}a_k
   =\int N_1(d\omega)\sum_{k<\sigma}a_k.
 \tag{AC3}
\]

Prove AC3 first for one k using AC2 and the measurable event k<sigma, then sum using Tonelli. No mean query-count assumption is needed. N_1 has finite mass c and is not the successful response probability: own Q'=N_1 restricted to MC's retained success E', normalized by m', whereas the peer RB notation Q means N_1/c. This proof uses N_1 directly and does not replace either law by the other.

## 2. Deterministic relative-covariance clock, including its overshoot

For 0<rho<1 define

\[
 B_\rho=1+\log(1/\rho),\qquad
 A_\rho(\omega)=\sum_{k<\sigma}
 \mathbf1_{\{\kappa_k\ge\rho\}}
 {\Delta\kappa_k\over\kappa_k}.
 \tag{AC4}
\]

The pathwise bound is

\[
                  0\le A_\rho\le B_\rho. \tag{AC5}
\]

Indeed kappa starts at one and never increases. Before the possible last step which crosses below rho, every counted step satisfies kappa_{k+1}>=rho and
(kappa_k−kappa_{k+1})/kappa_k <= log(kappa_k/kappa_{k+1}). Their sum telescopes to at most log(1/rho). There is at most one crossing step, whose relative decrement is at most one. That is the explicit overshoot term in B_rho; no bound on its after-query covariance is presumed. If there is no crossing, the +1 is unnecessary. The same argument for every finite truncation gives AC5 for an infinite sequence as well. Our actual pre-separation observations do not include a separating query, but the pathwise proof would even allow zero after the last crossing.

Combining AC3 and AC5 gives the actual source-weighted budget

\[
 E_P\sum_{k<\sigma}\mathbf1_{\{\kappa_k\ge\rho\}}
 R_{1,k}{\Delta\kappa_k\over\kappa_k}
 \le c B_\rho.
 \tag{AC6}
\]

Any further nonnegative predictable mask bounded by one can be inserted. If it vanishes unless U belongs to a fixed initial mark event A, the right side improves to Gamma(A) B_rho. The score is the remaining-graph relative covariance decrement, not a Gaussian query count or an initial mark moment. It is bounded pathwise under N_1, so an uncontrolled late value of R_1 causes no extra assumption in AC6.

## 3. Exact branch factorization and the signed transverse term

At a nonbridge query take any actual decomposition of its connected component H into a connected core B containing e=uv and a finite collection of connected one-vertex attachments H_z at z in B, with no other cross-piece edges. The choice is a function of the original prefix and next edge, before its answer and independent of the indexing targets. The trivial B=H is allowed. No smallness or existence probability for a useful erasure is assumed.

For the actual first source S in H set S_z=S intersect (H_z minus {z}), p_z=|S_z| mod 2, S_z^*=S_z triangle p_z{z}, q_z=g_{H_z}(S_z^*)>0. Put alpha=product_z q_z and S_B=(S intersect B) triangle {z:p_z=1}. Conditional spin factorization at the articulation vertices gives

\[
 g_H(S)=\alpha g_B(S_B),\qquad
 g_{H-e}(S)=\alpha g_{B-e}(S_B). \tag{AC7}
\]

Other graph components factor and cancel. Actual source membership at an attachment vertex is allocated by this projected parity rule, not copied to both pieces.

For x projecting to z=pi_B(x), define R_x=1, v_x=1 when x is in B, and otherwise

\[
 R_x={g_{H_z}(S_z^*\triangle x\triangle z)\over q_z},
 \qquad v_x=G_{H_z}(x,z)>0.
 \tag{AC8}
\]

GKS gives R_x>=v_x. For distinct projections z,z' let R=R_xR_y and v=v_xv_y. The source and vacuum factorizations give, on H and after deleting e,

\[
 r_H^{xy}=R r_B^{zz'},\qquad
 G_H(x,y)=vG_B(z,z'),\qquad
 \Delta_H(x,y)=v\Delta_B(z,z').
 \tag{AC9}
\]

Both original and changed first-colour query probabilities coincide with their respective core probabilities, because the same positive attachment factors cancel within each query ratio. By GKS, r_B>=G_B; hence

\[
                  1\le {R\over v}\le {r_H^{xy}\over G_H(x,y)}
                     ={R_{1,k}\over\kappa_k}. \tag{AC10}
\]

This pointwise comparison uses no first-colour likelihood cutoff. It does not claim that R or R_1/kappa has a graph-uniform bound.

To keep signs explicit, on D_B=B−e set a=g_{D_B}(S_B), b=g_{D_B}(S_B triangle uv), N=a+tb, gamma=G_{D_B}(u,v), A=(a−gamma b)/(1−gamma²), B_0=(b−gamma a)/(1−gamma²). For core targets z,z', set g=G_{D_B}(z,z'), h=g_{D_B}(uv triangle zz'), a_xy=g_{D_B}(S_B triangle zz') and b_xy=g_{D_B}(S_B triangle uv triangle zz'). Define the signed actual and canonical variations

\[
 d_B={t(a b_{xy}-b a_{xy})\over N^2},\qquad
 d_B^0={t(A^2-B_0^2)(h-\gamma g)\over N^2}.
 \tag{AC11}
\]

Let J_B=|d_B|, J_B^0=|d_B^0| and T_B=|d_B−d_B^0|. Thus T_B is peer T's t|W_B|/N². Its proved all-odds canonical inequality is J_B^0<=t^−2 Delta_B. Exact factorization gives

\[
 d_H=R d_B,\quad d_H^0=v d_B^0,\quad
 d_H-d_H^0=R(d_B-d_B^0)+(R-v)d_B^0. \tag{AC12}
\]

It follows, without assuming the canonical sign is positive, that

\[
 |T_H-R T_B|\le(R-v)J_B^0
 \le t^{-2}\left({R\over v}-1\right)\Delta_H. \tag{AC13}
\]

Define U_H=[J_H−J_H^0]_+ and U_B=[J_B−J_B^0]_+. The elementary positive-part inequality for adding the nonnegative number (R−v)J_B^0 yields

\[
 0\le D_U:=U_H-RU_B
 \le(R-v)J_B^0.
 \tag{AC14}
\]

For targets with equal projection the query kernels agree before and after the target insertion, the vacuum correlation does not depend on e, and J_H,J_H^0,T_H are zero. Set all branch discrepancies to zero there. Diagonal targets are included. Connected targets outside the query component also have zero query cost; targets already separated are outside the T observation. These facts avoid using a false cross-component source ratio.

## 4. A true original-law amplification payment without a first-likelihood band

Let chi_k(x,y) be any predictable [0,1] mask supported on k<sigma, nonbridge queries, distinct projections and kappa_k>=rho. Define the original branch mean by the nonnegative local discrepancy, never by subtracting two integrated occupations:

\[
 \mathfrak D_U(\chi)={1\over V}E_\mu\sum_{k,x,y}
 w_xw_y\chi_k(x,y)D_{U,k}(x,y).
 \tag{AC15}
\]

By AC10, AC13–14, the original target prior and AC6,

\[
 \begin{aligned}
 \mathfrak D_U(\chi)
 &\le t^{-2}E_P\sum_{k<\sigma}\chi_k
 \left({R_{1,k}\over\kappa_k}-1\right)\Delta\kappa_k\\
 &\le t^{-2}E_P\sum_{k<\sigma}\mathbf1_{\{\kappa_k\ge\rho\}}
 R_{1,k}{\Delta\kappa_k\over\kappa_k}
 \le c t^{-2}B_\rho.
 \end{aligned} \tag{AC16}
\]

The same bound controls the original mean of |T_H−R T_B| and hence the positive difference [T_H−R T_B]_+. The conversion is exact: Delta_H/G_0=Delta kappa and P's target density is w_xw_y G_0/V. The generating-pair/source weights remain those of mu. The first inequality uses R_1/kappa>=1 from actual GKS, so all terms are nonnegative. The negative −1 may be dropped safely. This is a finite, proved original source-weighted mean even if the remaining core occupation is infinite.

By comparison, peer RB proves the sharper rate (L−1)t^−2 l when a sector already guarantees R_1/kappa<=L. AC16 pays the larger sector kappa>=rho with an O_rho(1) bound and no first-R_1 band. The two estimates have different sectors and rates; neither replaces the other by an equality.

## 5. Exact positive allocation for the actual KL remainder

Let I_H=r_H d_Ber(q_H||p_H) and I_B=r_B d_Ber(q_B||p_B) be actual first-colour source-weighted local KL costs. AC9 and equality of the query kernels prove the exact identity

\[
                           I_H=R I_B. \tag{AC17}
\]

Fix a deterministic integer D>=1 and restrict chi to the actual alternate-path distance ell_e<=D. Any alternate u-v path can be taken in B: a simple path cannot enter an attachment and leave at a different core vertex. Hence H and B have the same shortest alternate distance. Own AD supplies I_H<=b_D J_H and I_B<=b_D J_B, with b_D=2D log(1/t).

Define, pointwise,

\[
 C_H=\min\{I_H,b_DJ_H^0\},\quad
 L_H=[I_H-b_DJ_H^0]_+,\quad L_B=[I_B-b_DJ_B^0]_+,
 \qquad D_{\rm KL}=L_H-RL_B.
 \tag{AC18}
\]

Since I_H=R I_B and J_H^0=vJ_B^0, the two positive parts in AC18 differ by adding b_D(R−v)J_B^0. Thus

\[
 0\le D_{\rm KL}\le b_D(R-v)J_B^0,\qquad
 I_H=C_H+RL_B+D_{\rm KL}. \tag{AC19}
\]

This is an allocation of the actual local KL cost into three nonnegative pieces. D_KL is not an asserted KL of an artificial canonical kernel. It is at most I_H and remains defined even when its original mean is studied together with infinite core occupation. The original full Gaussian averages therefore obey

\[
 {1\over V}E_\mu\sum_{k,x,y}w_xw_y\chi_k D_{{\rm KL},k}
 \le b_D c t^{-2}B_\rho,\qquad
 {1\over V}E_\mu\sum_{k,x,y}w_xw_y\chi_k C_{H,k}
 \le b_D t^{-2}l.
 \tag{AC20}
\]

The second inequality is the existing canonical deletion payment; its mask can be dropped on the nonnegative Delta_H bound. The first is the new AC16 clock payment multiplied by b_D. Extra initial macro-mark masks are allowed and improve c to Gamma(A) in the first bound. No finite mean lifetime is assumed, and no infinity-minus-infinity expression is used.

For fixed rho, this branch allocation costs O(D), so for any deterministic D_R=o(J_R), J_R=log(1/delta_R), it is o(J_R) along the same hypothetical IP-H family. A concrete choice is D_R=3+ceil(J_R^alpha) with 0<=alpha<1, so even the constant choice admits cubic detours. The parameter is chosen only after the fixed-R critical construction. More generally it suffices that D_R[1+log(1/rho_R)]=o(J_R). The remaining core term R L_B, the kappa<rho region and longer detours are not paid by AC20. This statement gives no total source-information upper bound or deficit floor.

## 6. Law, amplitude and preservation boundary

The proof has not stopped or conditioned on the retention test; it has merely bounded a pre-query sector of an already legitimate sigma<=T observation. In particular it does not assert that deleting the kappa<rho histories preserves Q' mass. Their original probability can be bounded by l/(1−rho), but their first-colour measure need not have that bound without additional density control. The successful response, its four macro marks and its original H lower bound remain exactly those of MC when sigma=S is chosen.

Likewise, peer RB's first-likelihood band cannot be relabelled as that successful response. If a retained old-success event F is observable at a stop equal to T on F and has R_{1,T}<=Lambda there, then N_1(F)=E_P[R_{1,T};F]<=Lambda P(E)<=Lambda delta. A fixed Lambda cannot retain O(1) of the old successful mass. Peer RB instead supplies a pre-exit variation/amplitude statement under N_1/c. No unread LB/TV proof is used here to import that statement into own conditional-history entropy. A separately defined crossing-response experiment might address that issue, but no such new event or theorem is assumed by this manuscript.

GS's valid arbitrary-source envelope still leaves the actual core potential occupation. In its notation an upper envelope is proportional to
2t(a+b)/(a+tb)^2 times the routed observer mass times sum over s in S_B minus {u,v} of its conditional covariance potential. Neither the Schur residual variance nor that source-potential sum is the ordinary deletion loss. The exact erasure might have B=H and no gain. AC20 pays the exterior normalization mismatch, not the resulting core.

## 7. Limits, sources and contribution

All local formulas start on a genuine finite graph with actual feasible sources, then pass at fixed physical marks and fixed finite revealed prefix through the established free outer-box limit. Use only finitely many actual one-vertex attachments; their pieces and core may be infinite. Positive finite-source connections and the actual finite alternate path are eventually present in the approximants, and their positive limiting spin ratios give AC7–13, as in own AD. No infinite block-tree assertion is used. The mask and the actual kappa threshold are evaluated directly in the limiting prefix, not passed as discontinuous indicators through weak convergence.

At fixed real R, first retain finite target sums/history truncations when proving integral identities. Actual Gaussian summability and nonnegative sums then allow the complete target and history limits. AC2 is already proper for the full fixed-R law, and AC5 is pathwise, so AC6/16/20 follow by Tonelli with their explicit finite right sides. There is no source-uniform lower denominator, finite E tau, growing-source/outer-volume exchange or all-real H envelope assumption. The upper payments are all-real; comparison to J_R uses only the same IP-H family as the existing lower bound.

Peer source pin: `a001459d35231f05e4138666ceb04658f157270c`.

- `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-articulation-payment-batch25.md`: fully read all 286 raw LF, 20,584 B, blob `f265929cf59a82267ae0a962dfa5ace2b69c097b`, SHA256 `dd6297ecd5e01784f56858bead8988e407d52bbc7e004c2a0610cf721bd3ed81`. RB9–22 supply the credited source/vacuum branch distinction, local signed decomposition and bounded-ratio ordinary-loss payment. Their factorization is itself credited there to our unit's AD. The new clock extension is not claimed to be contained in RB. RB's LB/TV-dependent amplitude lower bound is not adopted without reading its required ancestors.
- `work/general-source-conditional-residual-batch25.md` in the same peer unit: fully read all 240 raw LF, 19,357 B, blob `891e9aea7c195dee5a48aff8e645fe466d5bc72a`, SHA256 `3c9650438685a383de55c5f54258ac8fd5cbaa51e82e3056b9cfeeac5a7cc79a`. Its complete four-FKG-envelope proof and exact component cancellation are valid local inputs, but no averaged core payment is adopted. The optional DSS input is not required or adopted here.
- Peer T-v2, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`, was previously fully read; it provides AC11's determinant decomposition and J0<=t^−2 Delta. Its exact scope is `p29-peer334-transverse-intake.md`.
- Own AD full prior read: `p27-articulation-detour-information.md`, blob `fa12bff38d243fd0cfede5c07e791f51caeae0c7`, SHA256 `86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454`.
- Own IH and MC full prior read: `p27-native-prefix-chain.md`, blob `20a46f1520944cf769ff1b7f05be05c2660df841`, SHA256 `dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19`; `p29-native-matched-likelihood-censoring.md`, blob `ec9d2945b16f0222249154932cbc2414c1e1e676`, SHA256 `015e96e78abbf92bd5353ea0dddd598ae423640c2e2e4b468c81e33332d66616`. MC raw LF1–125 was freshly reread here for the exact original four-mark law, total mass and stopped-density normalization. Their KS ancestry retains the established source scope; no new full external-primary audit is claimed.

Peer334 audit_native developed RB's source-routing mismatch payment and GS's arbitrary-source envelope; these are actual precursor contributions. The present relative-covariance path clock, its N_1 weighted transfer, the unrestricted-first-likelihood sector payment and the positive KL allocation composition were derived here by p26_native. Our root's separate crossing-response proposal was communicated after the clock candidate and was not used as a premise or included as this manuscript's result. Parent coordination is not independent review. No new external primary theorem, numerical enumeration, simulation or mathematical checker is used. File hashes verify identity only. A complete nonauthor review is still required before canonical adoption.
