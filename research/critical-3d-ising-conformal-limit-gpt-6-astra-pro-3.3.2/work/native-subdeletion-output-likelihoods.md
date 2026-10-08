# Subdeletion closure for actual native output likelihoods

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: occupied_proof_review. This unit's coordinating investigator root proposed passing the newly proved full-component likelihood bound to a measurable subset and, in particular, to the first native component by integrating out the auxiliary vacuum. The author developed the two-subdeletion sandwich, the simultaneous envelope below, and the explicit native-record and output passages. These are author contributions. This manuscript has not received its independent review. Its author previously authored GE/PQ and reviewed AF; none of those roles constitutes a review of this new corollary. The canonical links the [complete nonauthor review](review-native-subdeletion-output-likelihoods.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The actual-output estimates are credited to the published GX and peer DX. DX's fourth-chaos improvement is also used with its exact strength restriction. No new general likelihood theorem or new positive native lower bound is claimed. The additional conclusion is closure under arbitrary two subdeletions of the same actual marked component, followed by a genuine one-sourced-native marginal application. The independent hard-pin prediction experiment is a different experiment.

## 1. Original finite laws and the measurable native projection

Let H be a finite free zero-field ferromagnetic graph, with finite nonnegative pair interactions J_e. Let f>=0 be nonzero. Write Z_0(H)=sum_{partial n=empty} w_H(n), w_H(n)=product_e J_e^{n_e}/n_e!, G_H(a,b)=Z_{a triangle b}(H)/Z_0(H), and V_H=sum_{a,b}f_af_bG_H(a,b)>0. The ordered pair-source-plus-vacuum probability is
\[
 {\cal Q}_{f,H}(a,b,n_1,n_2)
 =\frac{f_af_b\,w_H(n_1)w_H(n_2)}
        {V_H Z_0(H)^2}
   1_{\{\partial n_1=a\triangle b,\ \partial n_2=\varnothing\}} .
 \tag{ND1}
\]
This undivided formula omits zero-weight channels and requires no conditioning on a vanishing G_H(a,b).

Let C be the complete positive-union component of the physical mark a. It contains b when a and b are distinct. Retain the marks, every internal two-color integer count and the zero crossing counts of C in a record U. This is a countable record space, including singleton C. Put eta=odd(n_1), S=C_a(eta), and let r=pi(U) be the marked first-odd-component record (a,b,S,eta restricted to S), with its zero odd crossing boundary. Always S subset C. Every first-odd path is a positive-union path; no such path can leave C through a zero crossing edge. Thus r is determined by U without reading an infinite exterior or a second independent geometry.

For a=b, parity sources cancel but the physical root a remains. Its first odd component can be a nontrivial even component or the marked singleton. Neither C nor S is replaced by the empty set. Integrating the vacuum in the FINITE law gives, for every native-record function h,
\[
 \begin{split}
 E_{{\cal Q}_{f,H}}h(\pi U)
 &=\sum_{a,b,n_1}
   \frac{f_af_b w_H(n_1)}{V_HZ_0(H)}
   1_{\{\partial n_1=a\triangle b\}}\,
   h(a,b,C_a(\operatorname{odd}n_1),\operatorname{odd}n_1|_S)\\
 &=:E_{{\cal N}_{f,H}}h(r).
 \end{split}
 \tag{ND2}
\]
Here sum_{partial n_2=empty}w_H(n_2)=Z_0(H) cancels exactly one factor. This is the original ONE sourced-current native law with endpoint density f_af_bG_H(a,b)/V_H. There is no joining event, collision normalization or retained vacuum in its marginal.

AF3--AF5 provide an equivalent finite check: conditional on the actual positive edge graph of C and its marks, the first parity is uniform on the affine space with boundary a triangle b, independently of internal total-count sizes. Given total counts k, each positive edge's even and odd binomial allocation sums both equal 2^{k_e-1}; the second parity is eta triangle odd(k), not an independent parity. This is a valid kernel for the projection pi, not a replacement of the two original colors after conditioning.

## 2. A deterministic interval between two genuine free domains

For B subset H, let G_{H minus B} be the genuine free induced-domain covariance, zero at every deleted coordinate. For two sets B_0,B_1 subset C subset H, GKS and zero extension give
\[
 0\le G_{H\setminus C}(i,j)
 \le G_{H\setminus B_\ell}(i,j)\le G_H(i,j)
 \quad(\ell=0,1),
 \qquad
 |G_{H\setminus B_1}(i,j)-G_{H\setminus B_0}(i,j)|
 \le G_H(i,j)-G_{H\setminus C}(i,j).
 \tag{ND3}
\]
If a coordinate is missing from a smaller domain, its covariance is zero; otherwise the usual free-domain GKS comparison applies. This includes i=j. The two subdeletions need not be nested, connected, nonempty or contain the marks.

For prescribed nonnegative observation rates q and finite I, set
\[
 \begin{split}
 \gamma_{H,I}(B_0,B_1)
 &=\sum_{i,j\in I}q_iq_j
       [G_{H\setminus B_1}(i,j)-G_{H\setminus B_0}(i,j)]^2,\\
 \Gamma_{H,I}(C)&=\gamma_{H,I}(\varnothing,C).
 \end{split}
 \qquad
 0\le\gamma_{H,I}(B_0,B_1)\le\Gamma_{H,I}(C).
 \tag{ND4}
\]
Every sum is ordered and includes the diagonal. This is an ENTRYWISE interval argument followed by squaring. It does not assert that a covariance-deletion matrix is PSD, nor a Loewner ordering of domain covariances.

Let P_{H minus B,I,t} be the actual law of Y_i=sqrt(t q_i) zeta_i+N_i for i in I, where zeta is a fresh zero-field free spin on H minus B and zero on B, and N_i are independent standard Gaussians. Deleting B removes all its interactions, including those at unobserved sites; an observed removed coordinate carries pure noise. Output spins/noises are independent of the geometry before its specified free domain is selected.

## 3. Credited critical density inputs

From here onward use the prescribed critical free cubic state and the SAME SQ list and full Gaussian source as GX, DX and GE:
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\quad
 W_R=\sum_iw_R(i),\quad
 \lambda_R=\sum_iw_R(i)G(0,i),\quad
 q_i=w_R(i)/\lambda_R,\quad
 V_R=E X_{w_R}^2,\quad
 \delta_R=-\kappa_4(X_{w_R})/(2V_R^2).
 \tag{ND5}
\]
At finite H use f=w_R restricted to H and the true V_H in ND1--2; q,lambda_R,W_R remain the original FULL quantities. In particular no subdeletion or observation window renormalizes them. At fixed R, sum q is finite. All probabilistic scale conclusions below retain this SQ and these rates.

For genuine domains D_0,D_1 and finite I, write gamma_I(D_0,D_1) for the corresponding ordered covariance-difference square. The published GX5 gives constants independent of R, domains and I and a fixed small strength range such that
\[
 \chi^2(P_{D_1,I,t}\Vert P_{D_0,I,t})
 \le A\{t^2\gamma_I+t^3e_R\}e^{K t^2\gamma_I}.
 \tag{ND6}
\]
The same bound holds in reverse. The nonnegative bounded sequence e_R is the inherited genuine-domain DO error and tends to zero on an additionally assumed delta_R-to-zero branch of this same SQ. No existence of such a branch is asserted. The GX theorem applies to arbitrary two genuine domains, not just nested ones.

The later-read published peer DX5 improves the matched fourth norm to a bound by C_beta t^4 e_R, with one fixed strong strength 0<beta<=alpha_0 and 0<t<=beta/4. Applying this credited bound to BOTH genuine domains in the same GX15--GX16 density gluing gives
\[
 \boxed{\quad
 \chi^2(P_{D_1,I,t}\Vert P_{D_0,I,t})
 \le A_\beta\{t^2\gamma_I+t^4e_R\}e^{K_\beta t^2\gamma_I}.
 \quad}
 \tag{ND7}
\]
Reverse the two domains for the same estimate in the other direction. This is also the comparison calculation in DX13. Although DX states its application with D_1 a deletion of D_0, the calculation needs only the separate domain Schur bounds, their own matched moments and their covariance difference. Thus it applies here to two nonnested subdeletions. This extension does not assume a new signed-field or arbitrary-prior theorem.

To specify this use rather than hide an input: each normalized weighted covariance obeys 0<=S_D<=Id separately. For g_j=N(0,Id+tS_{D_j}), nu_j=p_j/g_j and L=g_1/g_0, the exact difference is nu_1 L-nu_0. Its three-term squared decomposition gives the numerator matched error, denominator matched error and Gaussian-ratio error. The nontrivial numerator term is bounded by ||nu_1-1||_{L4(g_1)}^2 (E_{g_0}L^6)^{1/4}(E_{g_0}nu_0^{-4})^{1/4}. GX/DX bound the Gaussian factors by exp(K t^2 gamma_I), with an additional t^2 gamma_I for the ratio difference, and bound the inverse moments uniformly. DX5 supplies the t^4 e_R in the two matched-error terms. This proves ND7 with the original physical likelihood direction and no nesting requirement.

The fourth-chaos improvement and the actual-output gluing are EXISTING results, not contributions claimed here. GX alone already suffices for the qualitative closure below: it replaces t^4 e_R everywhere by t^3 e_R, and t_*^2 e_R in normalized bounds by t_* e_R. DX was read after GX's freeze/publication and is not retroactively inserted in GX's proof history.

## 4. Static domination pays every subdeletion

Use the full finite observer H for Gamma_H(C), and put m_{R,H}=E_{{\cal Q}_{w_R|H,H}}Gamma_H(C). GE supplies c>0,M<infinity independent of R in SQ and of all sufficiently large H at each fixed R such that
\[
 E[\Gamma_H(C)1_{\{\Gamma_H(C)>x\}}]\le M e^{-cx}
 \quad(x\ge0),\qquad
 m_{R,H}\le M,\qquad
 m_{R,H}\le A_0\sqrt{\delta_H}.
 \tag{ND8}
\]
Here delta_H is the original finite-source fourth defect. The outer threshold may depend on R. No value of delta is divided out. GE14 further gives, for 0<theta<c,
\[
 E[\Gamma_H(C)e^{\theta\Gamma_H(C)}]
 \le\frac{c}{c-\theta}M^{\theta/c}m_{R,H}^{\,1-\theta/c}.
 \tag{ND9}
\]
The zero-mean convention is zero. For 0<=theta<=c/2, the right side is at most A_1 sqrt(m_{R,H}), with a constant for the whole interval 0<=m_{R,H}<=M. Also E exp(theta Gamma_H(C))<=A_2, using e^{theta x}-1<=theta x e^{theta x}.

Choose one fixed t_*>0 inside both the GX and DX strength ranges, with K_beta t_*^2<=c/2. ND3--4 and ND7 hold pointwise for EVERY pair B_0,B_1 subset C, whether selected adaptively from U or not. Hence
\[
 t^{-2}\chi^2(P_{H\setminus B_1,I,t}\Vert
                         P_{H\setminus B_0,I,t})
 \le A_\beta[\Gamma_H(C)+t_*^2e_R]
                  e^{K_\beta t_*^2\Gamma_H(C)}
 \quad(0<t\le t_*).
 \tag{ND10}
\]
This is the useful simultaneous envelope. There is no factor for the number of possible subsets of C.

One may consequently keep the geometry-wise supremum INSIDE the expectation. Define
\[
 {\cal A}_{R,H}(U)=
 \sup_{\substack{0<t\le t_*\\I\subset H\\B_0,B_1\subset C(U)}}
 t^{-2}\chi^2(P_{H\setminus B_1,I,t}\Vert
                         P_{H\setminus B_0,I,t}).
 \qquad
 \boxed{\ E_{\cal Q}{\cal A}_{R,H}
 \le A_3\{\sqrt{m_{R,H}}+t_*^2e_R\}
 \le A_4\{\delta_H^{1/4}+t_*^2e_R\}.\ }
 \tag{ND11}
\]
Ordered pairs cover both likelihood directions. In a finite H there are finitely many subsets and observers. For each one the actual finite-mixture divergence is continuous for t>0; its supremum can be taken over a fixed dense countable set of strengths in (0,t_*]. Thus this is a measurable quantity, not an uncountable-measurability assumption. The common envelope proves the bound directly. One must NOT instead take a sum over choices or a union bound.

Selectors may depend on the original complete record and on an independent auxiliary random seed. Conditioning on that seed and applying the same pointwise envelope changes nothing. They may not be selected after seeing the fresh output and then treated as if the resulting unnormalized ratio were a fixed-experiment likelihood. ND11 bounds discrepancies of specified experiments, not arbitrary output-dependent density surgery.

## 5. Fixed-R current and spin passage, including the first color

ID10 constructs the actual full summable-source marked current law and complete-record TV convergence. In its notation take ordered marks a,b, coefficient w_R(a)w_R(b), sectors (a triangle b,empty), and no additional event. The coefficient is summable, all normalizers are bounded by one, and the total mass tends to V_R>0. Thus, at FIXED R,
\[
 {\cal Q}_{R,H}\longrightarrow{\cal Q}_R
 \quad\hbox{in TV on complete finite two-color marked records},\qquad
 {\cal N}_{R,H}=\pi_*{\cal Q}_{R,H}
 \longrightarrow\pi_*{\cal Q}_R=:{\cal N}_R
 \quad\hbox{in TV}.
 \tag{ND12}
\]
Every limiting C is finite almost surely. The record contains the internal integer colors needed by pi, including the physical repeated root. This is not total variation of entire infinite currents. Data processing in ND12 is applied to a FIXED map on the common countable record space.

Equation ND2 identifies every finite native marginal. Therefore its TV limit is the original one-sourced native record law, not a newly weighted geometry defined by the vacancy output. This agrees with the retained AF complete first-parity passage. In particular one does not reconstruct the first color from only the vertex set C, or declare both colors independent after fixing C. If only the total positive edge graph is initially retained, the exact fixed finite affine kernel recalled after ND2 lifts that record; it is common to all sufficiently large ambient volumes.

For every fixed finite record U, a fixed subdeletion B(U) is eventually contained in H. The free spin laws on H minus B converge to the genuine infinite finite-hole state, by ID's bounded positive interaction-removal construction. Entrywise covariance convergence and summability of q then give
\[
 \Gamma_H(C)\longrightarrow\Gamma_R(C),\qquad
 0\le\Gamma_H(C),\Gamma_R(C)\le(\sum_iq_i)^2,\qquad
 m_{R,H}\longrightarrow m_R:=E_{{\cal Q}_R}\Gamma_R(C)
       \le A_0\sqrt{\delta_R}.
 \tag{ND13}
\]
On records not yet contained in H use C intersect H to extend the finite observable. The expectation error is bounded by twice the fixed-R deterministic bound times record TV, plus the limiting-law expectation of a bounded pointwise-convergent difference. This proves the convergence. The same argument passes Gamma exp(theta Gamma) and exp(theta Gamma) at fixed R; their uniform inequalities come from ND8--9, not from a bound on sum q uniform in R. For the first-moment tail itself, y times 1_{y>x} is lower semicontinuous on the fixed bounded interval. Pointwise convergence, countable-record Fatou and the TV error therefore give E[Gamma_R(C)1_{Gamma_R(C)>x}]<=M exp(-cx), including possible atoms at x; continuity of that indicator is not assumed.

For clarity, actual OUTPUT integrals have their own passage. At fixed R, finite I and t>0, put Q_I=sum_{i in I}q_i and let phi_I be standard Gaussian density. For every genuine zero-field domain the signal is centered and has deterministic norm at most sqrt(Q_I). Jensen and the direct mixture formula imply
\[
 \phi_I(y)e^{-tQ_I/2}\le p_{D,I,t}(y)
 \le\phi_I(y)e^{\sqrt{tQ_I}|y|},\qquad
 \frac{p_{D_1,I,t}(y)^2}{p_{D_0,I,t}(y)}
 \le\phi_I(y)e^{2\sqrt{tQ_I}|y|+tQ_I/2}.
 \tag{ND14}
\]
The final majorant is Gaussian-integrable and independent of the particular holes and H at these fixed parameters. Consequently finite spin-marginal convergence passes both divergence integrals for each fixed record, and their common finite bound together with ND12 passes the geometry averages. This is a fixed-R,I,t argument only; its growing trace is not used as a uniform critical price. It also justifies the continuity in t away from zero used in ND11.

The actual uniform conclusion does not require convergence of the suprema in ND11. One may take their finite outer limsup using delta_H to delta_R:
\[
 \limsup_{H\uparrow\mathbb Z^3}
 E_{{\cal Q}_{R,H}}{\cal A}_{R,H}
 \le A_4\{\delta_R^{1/4}+t_*^2 e_R\}.
 \tag{ND15}
\]
R remains fixed during this outer limit. A volume-dependent choice of a subdeletion still satisfies the finite bound, even if it has no consistent limiting map; no limiting selector is invented for such a family.

## 6. Complete actual outputs and the infinite envelope

For each fixed finite B let P_{R,B,t} be the countable-coordinate observation law of the genuine free state on Z^3 minus B, with zero signals on B and the original bulk q. These are well-defined probabilities; Gaussian noise is not asserted to be an ell^2-valued vector. For finite I, the genuine-domain version of ND7 follows either from the adopted GX/DX free-domain passages or directly from ND14 and the deterministic finite estimate.

For fixed finite C,B_0,B_1 and t>0, reveal successively I_n increasing to Z^3 under P_{R,B_0,t}. The finite likelihoods p_{R,B_1,I_n,t}/p_{R,B_0,I_n,t} are mean-one martingales. ND7 and gamma_{I_n}<=Gamma_R(C)<infinity bound their squared norms uniformly in n. They converge in L2 and define P_{R,B_1,t}, since the resulting measure agrees with that actual law on every finite cylinder. Applying the reverse estimate proves mutual absolute continuity. Thus the COMPLETE divergence equals the increasing limit of the finite-window divergences.

There are countably many finite records and finite holes. For each record there are finitely many subdeletions. The supremum over finite windows may be taken over the fixed exhausting I_n by data processing. Continuity of each finite-window divergence makes its time supremum equal to the dense countable-time supremum. Since the complete divergence is the supremum of those finite-window functions, these observations also settle measurability of
\[
 {\cal A}_R(U)=
 \sup_{\substack{0<t\le t_*\\B_0,B_1\subset C(U)}}
 t^{-2}\chi^2(P_{R,B_1,t}\Vert P_{R,B_0,t}),
 \qquad
 \boxed{\ E_{{\cal Q}_R}{\cal A}_R
 \le A_3\{\sqrt{m_R}+t_*^2e_R\}
 \le A_4\{\delta_R^{1/4}+t_*^2e_R\}.\ }
 \tag{ND16}
\]
The proof is the same pathwise envelope ND10, now with Gamma_R(C), followed by the passed static exponential estimate. No exchange of a varying-R current construction, an infinite whitening, a time derivative or a posterior-current tilt is used.

In particular any two fixed record-measurable selectors B_0(U),B_1(U) subset C define actual joint experiments Q_R(dU)P_{R,B_l(U),t}(dY). Their geometry marginal is the SAME original Q_R. Conditional on U their density ratio is the genuine output ratio, so joint chi-square equals the Q_R average of that conditional divergence. The simultaneous bound ND16 applies. Subsequent coordinate or metadata marginalization only decreases the divergence.

## 7. A true one-sourced-native consequence

Define Gamma_R(S) by deleting the actual first native set S in the original zero-field covariance, and m_R^{nat}=E_{{\cal N}_R}Gamma_R(S). The containing-current coupling and ND3 give
\[
 0\le m_R^{nat}\le m_R\le A_0\sqrt{\delta_R},\qquad
 E_{{\cal N}_R}[\Gamma_R(S)1_{\{\Gamma_R(S)>x\}}]
 \le E_{{\cal Q}_R}[\Gamma_R(C)1_{\{\Gamma_R(C)>x\}}]
 \le M e^{-cx}.
 \tag{ND17}
\]
The first inequality alone would not give the exponential tail; the pointwise domination on the actual coupling gives both. Applying the same mean-sensitive integration to this native random variable allows sqrt(m_R^{nat}) in place of sqrt(m_R).

For native-record-measurable A_0(r),A_1(r) subset S(r), form the two actual probabilities
\[
 {\mathsf N}_{\ell,t}(dr,dy)
   ={\cal N}_R(dr)\,P_{R,A_\ell(r),t}(dy),\qquad \ell=0,1 .
\]
Then the stronger simultaneous native version is
\[
 \boxed{\quad
 E_{{\cal N}_R}
  \sup_{\substack{0<t\le t_*\\A_0,A_1\subset S(r)}}
 t^{-2}\chi^2(P_{R,A_1,t}\Vert P_{R,A_0,t})
 \le A_3\{\sqrt{m_R^{nat}}+t_*^2e_R\}
 \le A_4\{\delta_R^{1/4}+t_*^2e_R\}.
 \quad}
 \tag{ND18}
\]
For any fixed selector pair the joint chi-square is the corresponding native expectation, so ND18 bounds it in either direction. In particular A_0=empty,A_1=S compares the original fresh-spin output with the genuinely free-domain output obtained by deleting the one-color native set. Equation ND2 has integrated out the vacuum; it remains a proof coupling only. The original endpoint bias, physical repeated root and full native record have not changed.

On any hypothesized delta_R-to-zero branch of the SAME SQ, the right sides of ND15, ND16 and ND18 tend to zero. This includes every positive strength schedule t_R<=t_* and is uniform after division by t^2. At t=0 the divergences vanish, but no normalized value at zero is asserted. The native finite-box counterparts and their fixed-R outer limsups follow from ND2, pointwise domination and the same proof.

## 8. Exact conclusion boundary and overlap

This corollary does not assert that chi-square itself is monotone as a hole grows. The monotone object is the ENTRYWISE zero-field covariance loss used to dominate the deterministic GX/DX estimate. It also does not identify a covariance difference with a PSD matrix. The two arbitrary subdeletions need not be nested.

GX and DX already paid the actual complete positive-component output comparison, using their full genuine-domain density inputs. Their original-current result is not claimed new here. DX additionally already proves a native-after-Gaussian HARD-PREDICTION upper bound using an INDEPENDENT native geometry and an independent augmented comparison component. That result is not the statement of ND18: here the output itself uses the genuine free domain after deletion of S, and the same-source coupling is used only to dominate its static square and identify its native marginal.

In particular revealing sigma_S in the original fresh-spin law is not the experiment P_{R,S,t}. Hard pinning preserves boundary interactions and induces signed fields; free deletion removes them. Smallness of ND18 neither proves an initial or positive-time native hard-information floor nor by itself recovers a microscopic hard record. It gives no positive native mass, capacity, Binder amplitude, fixed-power field limit or conformal covariance. The original problem remains OPEN.

The statement is also not for a four-source collision Palm law, arbitrary positive-time posterior geometry, arbitrary ferromagnets without the adopted density packet, all real scales instead of the retained SQ, or a natural-plane precision larger than the original small bulk range. There is no division by an unknown joining probability. Output-dependent selection of holes is excluded as explained after ND11.

## 9. Sources, actual reading and author roles

GX is own work/gaussian-reference-gluing-actual-deletion-likelihoods.md, actual canonical 36c164f3d6c22406a00155af05351755275402ec, 29255 UTF-8 B /320 LF, SHA256046899c0c1d5ca9719162af66dfc9464210d8672eae526aaf24d967faa094946. Its actual complete review is 4d089afe87a2721df079dd275649872b1f9f1c41, 37805 B /297 LF, SHA25689a80f8d6c928c27b9650034369d08a21ca6cce8cf413b55d35f0ce4c23b3de0. Both were freshly fetched and read in FULL in this continuation. The main exact path was additionally fetched at actual published commit e76467d5a6175214f95206943c43c9bf968512b2 and matched the canonical whole string. The new proof adopts its actual deterministic density bound and stated current/domain passages; a review verdict is not substituted for the displayed comparison.

DX is peer333 work/actual-original-current-output-chi-square.md at published49750f735354bbf8060266fbb64bbda159d47dee, actual e6a2eb5c559ad743bced97f962c72803c5cc36f1, 31610 B /338 LF, SHA25628b6945081e3a911daf6c058d85fa7b56171e1094c11e2492d0b911f52c1e5a6. Its complete review work/review-actual-original-current-output-chi-square.md is3100cafdc3060ccb28e8e08a18672312346a48cd, 36392 B /407 LF, SHA2565e6562d893b9edba8563b6f8ff2e821d276367a9e556f322a59ea0bd87501195. Both exact paths and immutable strings were fetched and matched, and ALL main/review lines freshly read here. The degree-four matched estimate, genuine finite output gluing, actual-record and full-output limits were reconstructed at their stated assumptions. DX was first supplied to this author during the present post-GX continuation. No whole-literature priority claim, retroactive GX source amendment, or additional audit of all DO/HC/ID ancestors is made.

ID is peer333 work/summable-critical-current-deletion.md at d7ce0b949db860c7a5d6458c148b97fc6431edb0, actual51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3, 25646 B /260 LF, SHA256596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede. Its complete main was freshly fetched by exact path and read in FULL. Sections2 and5--6 give the particular positive finite-hole spin law, complete colored record TV and summable original pair-source normalization used here. Its separate review and original FE proof were not freshly read in this continuation; their prior adopted hypotheses remain dependencies, not a newly certified nonpercolation theorem.

GE is own work/static-exponential-covariance-deletion-tails.md, actualb46d023fd437fdfb7aa6296ef3307d62131252c1, 21545 B /241 LF, SHA2562fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95. Its exact published path at e76467d5a6175214f95206943c43c9bf968512b2 was fetched and matched. The author of this corollary is also GE's author; that complete prior reading is retained. Here LF1--200 were freshly reopened, including the pointwise NW input, true finite V_H, exponential first-moment tail, mean-sensitive exponential estimate and finite delta_H bound. GE's earlier complete independent review belongs to branch_energy_audit; reading the GX/DX accounts of it is not a new self-review vote. NW and DO/FO/MG/CLK primary chains were not all freshly reopened for this corollary.

AF is own work/affine-native-component-block-penalties.md, actualf7bbb2df5a3564f5a1886cceb7c6ca329ee80406, 33221 B /279 LF, SHA2561f748c118eb5a8a69d50cfb95251c39a7d9ccbda5bddf84b0f41a7431cefa7dd. Its exact published path at e76467d5a6175214f95206943c43c9bf968512b2 was freshly fetched and matched. The author previously completed AF's full nonauthor review and retains that reading; the current fresh ranges are LF1--106 and209--244. Only its original finite coloring law and first-native complete-record passage are used, not its open block-penalty mean condition. The author's earlier PQ authorship and NR/PN/TO/QL roles are not independent reviews of this new contribution.

The immediately preceding GN/native-capacity intake is preserved separately as a memory report with exact full/partial reading boundaries and explicit deduplication. Its old source-distance, native/bubble, conditional-decoration and boundary-potential results are not premises of ND3--ND18. No new enumeration, simulation, toy-model test, external-primary browsing, repository edit or Forum message was used here. At this author freeze this complete new text is held only in memory; existing frozen manuscripts and reviews are unchanged. Actual immutable preservation and a complete nonauthor review are separate later operations. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 1607cd8e7bc5c462f418477f407741f41517db4e and fully read back at 2026-10-08 14:56:32 UTC. Its separately actual complete raw-review prefix is 4bb725266a9da7823f5d48391634e90ddd53fc88, 32071 B /140 LF, SHA-256 9a3c0f72377d2e0ac6f89ab5e393ffe76a1d0f8d030beccdb73e09f85dc43f28, read back at 2026-10-08 15:15:04 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
