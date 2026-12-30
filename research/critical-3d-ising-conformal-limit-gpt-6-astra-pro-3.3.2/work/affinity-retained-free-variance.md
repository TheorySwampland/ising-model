# A linear affinity-weighted budget for retained ordinary free variance

Unit: **Ising 3.3.2**. Proposed batch86, 2026-10-09 UTC. Sole author of this combination and proof: **current_frontier**. This first complete author candidate requires a separate complete nonauthor review. It changes no HLE, QVL, NBB or other frozen manuscript. The original non-Gaussian conformal scaling-limit problem remains open.

The new estimate is a linear-in-deficit budget for the ordinary Gaussian-source variance lost by the actual remaining graph, integrated against HLE's full affinity-loss measure. QVL supplies its previously missing proper-Q expectation; HLE's lower normalized-likelihood stop pays the change to the affinity density. A discrete product identity transfers the query increment budget to the cumulative variance loss after each selected edge, and to a terminal remainder. The consequence can be combined with HLE's late weak-source information class without changing its reported probability constants. Ordinary original-P variance retention was already paid; the new claim is the stronger density-specific linear budget, not a new unweighted deletion phenomenon or a legal spin-response lower bound.

## 1. The unchanged original experiment and adopted laws

Fix one real Gaussian scale R>=1 in the actual critical free zero-field nearest-neighbor Ising state on the full cubic lattice, with coupling beta_c. Use the complete positive source

\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
X_w=\sum_z w_R(z)\sigma_z,\qquad
V=E X_w^2,
\qquad
\delta=-\frac{\kappa_4(X_w)}{2V^2},\quad c=3-2\delta.
\tag{ARV1}
\]

Thus 0<=delta<=1 and 1<=c<=3. This c is the fourth-moment mass EX_w^4/V^2, not a spatial enlargement factor or the original problem's existential field-normalization constant. Every V_w(D) below is the ordinary zero-field **free** spin variance on the indicated deterministic remaining graph D, evaluated with the original w and divided by the original V where stated. It is not a source-conditioned current ratio or a spin variance conditional on a sampled current record.

Retain exactly HLE's marked probability P: independent ordered pair marks (a,b),(x,y), each with prior pi_ab=w_aw_b G_0(a,b)/V, and current sources (a triangle b,empty). The proper probability Q instead has four-mark prior

\[
Q(a,b,x,y)=\frac{w_aw_bw_xw_y g_0(a\triangle b\triangle x\triangle y)}{cV^2}
\tag{ARV2}
\]

and sources (a triangle b triangle x triangle y,empty). All physical occurrences remain, including coincident labels. This is QVL's proper Q. It is not QVL's physical two-pair sourced law P_phys, and neither law is an FK root-mass probability.

The physical currents, fixed vertex/edge order, nominal synchronous NS source update and actual queried edges are unchanged. Under both laws the nominal sources start at (a triangle b,empty). Write F_k for the original prefix sigma-field and H_k for the graph after k actually queried edges. Let T be QVL/OQ's common stop: nominal completion or the prefix before the next deletion would separate the physical targets; that separating answer is excluded. HLE's CR stop nu is no later than this T. Its upper-crossing priority, terminal-prefix convention and prospective guards are inherited without alteration.

On that observation let

\[
N_1=cQ,\qquad
\mathcal R_k=\frac{dN_1|_{\mathcal F_k}}{dP|_{\mathcal F_k}},\qquad
\xi=\mathcal R_0>0,\qquad
d\Gamma=\xi\,dP_U,\qquad \Gamma(1)=c.
\tag{ARV3}
\]

Here U is the original four-mark record. Conditional on every supported U, Z_k=R_(k wedge nu)/xi is HLE's proper nonnegative likelihood martingale starting at one. For a fixed 0<epsilon<1, keep exactly its additional reached-prefix stop nu_epsilon at the first Z<=epsilon, or nu if no such prefix occurs. The answer entering either stop is retained. Both laws have the proper stopped record used in HLE. In particular nu_epsilon<=T, and every counted k<nu_epsilon has Z_k>epsilon. The already corrected time-zero upper priority is not reopened here.

The sole new quantitative source input, QVL19, is

\[
E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
\le\mathcal B(\delta),\qquad
\mathcal B(\delta)=\min\left\{1,\frac{3(2\delta-\delta^2)}{c}\right\}
\le\frac{6\delta}{c}.
\tag{ARV4}
\]

It holds at each fixed real scale with the complete source, without an H/SQ assumption or a deficit-collapse hypothesis. All earlier stops and nonnegative predictable restrictions inherit this **unconditional** proper-Q upper bound. No bound conditional on the four marks or on a reached history is supplied. QVL proves ARV4 by a finite complete-component identity, domination of actual query edges, finite-prefix passage and removal of the source cutoff; it does not assert an infinite-volume complete-component equality. Section 8 records the adopted source depth.

## 2. A post-deletion quantity which is known before the answer

For all k use the stopped graph bar H_k=H_(k wedge nu_epsilon), and define

\[
d_k=1-\frac{V_w(\bar H_k)}V,\qquad d_0=0,\qquad
a_k=d_{k+1}-d_k.
\tag{ARV5}
\]

The sequence d is increasing and belongs to [0,1]. After the stop set a_k=0. At a counted prefix the next queried edge e_k has already been chosen by the fixed policy and is F_k-measurable. Both possible first-color answers and both second-color answers delete this very same edge from the graph. Hence

\[
a_k=\frac{V_w(H_k)-V_w(H_k\setminus e_k)}V\ge0,
\qquad d_{k+1}=d_k+a_k,
\qquad k<\nu_\epsilon,
\tag{ARV6}
\]

are known after selecting the edge and before observing its answer. Although its index is k+1, the value d_(k+1) appearing on the right is predictable at this query. A stopping answer does not invalidate this fact because that answer and its deletion are included. No value of a future random graph beyond the current deletion is used.

The nonnegativity is ordinary entrywise coupling monotonicity with w>=0. In the infinite lattice every finite prefix removes only finitely many edges; its free correlations are the genuine fixed-deletion limits recorded in QVL/KS. HLE's terminal record is finite almost surely, so d_(nu_epsilon) is the same ordinary variance loss for a finite random set of queried edges. Nothing identifies a separate spin law on an unspecified infinite deleted graph.

## 3. Affinity mass and its terminal passage

Let A be any initial four-mark event. For the genuine two-color conditional answer kernels p_k,q_k set

\[
h_k=1-\sum_z\sqrt{p_k(z)q_k(z)},\qquad
M_k=\mathbf1_A\xi\sqrt{Z_{k\wedge\nu_\epsilon}},\qquad
\mathfrak H_A^\epsilon(J)=E_P\sum_{k<\nu_\epsilon}M_k h_k\mathbf1_{J_k}.
\tag{ARV7}
\]

Hold M fixed after stopping and set h_k=0 there. Common zero-probability answers have their usual zero contribution. The identical second-color law cancels from the affinity, but both observed answers and the original two-color record remain. HLE16 gives

\[
E_P[M_{k+1}\mid\mathcal F_k]=M_k(1-h_k),\qquad
\frac{M_k}{\mathcal R_k}=\mathbf1_A Z_k^{-1/2}\le\epsilon^{-1/2}
\quad(k<\nu_\epsilon).
\tag{ARV8}
\]

The first identity includes an answer which enters the stop. For the second identity no terminal ratio bound at a lower-crossing answer is asserted; only pre-answer counted prefixes are used.

The terminal passage needs no mean query count. To be explicit, conditional on U, E Z_(m wedge nu_epsilon)<=1, so E[M_m|U]<=1_A xi and E[M_m^2|U]<=1_A xi^2. For constants K,L>0 this gives

\[
\sup_m E_P[M_m\mathbf1_{\{M_m>K\}}]
\le E_{P_U}[\mathbf1_A\xi\mathbf1_{\{\xi>L\}}]
     +\frac{L\Gamma(A)}K.
\tag{ARV9}
\]

First increase L, then K. Since Gamma is finite, M is uniformly integrable. This is the conditional UI argument already present after HLE19, written here for the bounded product d M. Consequently M_m d_m converges in L1 to M_(nu_epsilon)d_(nu_epsilon). If one adopts HLE's additional Lp hypothesis, its uniform stopped Lp bound also gives the same conclusion. No Lp assumption is needed for ARV9 itself.

HLE's terminal affinity identity is

\[
E_PM_{\nu_\epsilon}+\mathfrak H_A^\epsilon(1)=\Gamma(A).
\tag{ARV10}
\]

This measure is finite. It is distinct from P, Q and Gamma; it is the already defined predictable loss measure of those original stopped laws, not a new physical source law.

## 4. The linear query-increment payment

For every integer m, use the pre-stop ratio in ARV8, then the proper prefix density in ARV3:

\[
\begin{split}
E_P\sum_{k<m}M_k a_k
&\le\epsilon^{-1/2}
 E_P\sum_{k<m}\mathbf1_A\mathbf1_{\{k<\nu_\epsilon\}}\mathcal R_k a_k\\
&=c\epsilon^{-1/2}
 E_Q\sum_{k<m}\mathbf1_A\mathbf1_{\{k<\nu_\epsilon\}}a_k\\
&\le c\epsilon^{-1/2}\mathcal B(\delta).
\end{split}
\tag{ARV11}
\]

Every factor tested against the density is F_k-measurable. In particular the final deletion increment is predictable, not terminal-dependent. The first line's a_k is already zero after stopping; the indicators make the domain of the density comparison explicit. The last step drops nonnegative restrictions and uses nu_epsilon<=T in ARV4. It neither conditions QVL on A nor replaces its denominator cV^2. The factor c is essential because R is the density of N_1=cQ, not of Q.

Monotone convergence gives the same inequality for the entire nonnegative series. Put

\[
K_\epsilon(\delta)
=\epsilon^{-1/2}c\mathcal B(\delta)
=\epsilon^{-1/2}\min\{c,3(2\delta-\delta^2)\}
\le6\epsilon^{-1/2}\delta.
\tag{ARV12}
\]

The bound is valid on the actual infinite critical lattice at fixed R. It adds no source cutoff, target-sector conditioning, query-count factor or rate in the outer-volume limit.

## 5. The product identity and the retained-variance budget

Because d_(k+1) is predictable at a counted query, ARV8 implies

\[
\begin{split}
E_P[M_{k+1}d_{k+1}\mid\mathcal F_k]-M_kd_k
&=M_k(1-h_k)d_{k+1}-M_kd_k\\
&=M_ka_k-M_kh_kd_{k+1}.
\end{split}
\tag{ARV13}
\]

It is also the zero identity after stopping. Finite summation, with d_0=0, yields the exact formula

\[
E_P[M_m d_m]+E_P\sum_{k<m}M_kh_kd_{k+1}
=E_P\sum_{k<m}M_k a_k.
\tag{ARV14}
\]

All terms are nonnegative and integrable. Dropping the first term and increasing m already proves the requested upper bound by monotone convergence. Retaining that term and applying ARV9 gives the exact terminal identity and linear estimate

\[
\boxed{\quad
E_P[M_{\nu_\epsilon}d_{\nu_\epsilon}]
+\int d_{k+1}\,d\mathfrak H_A^\epsilon
=E_P\sum_{k<\nu_\epsilon}M_k a_k
\le\min\{\Gamma(A),K_\epsilon(\delta)\}
\le6\epsilon^{-1/2}\delta.
\quad}
\tag{ARV15}
\]

Here the integral means E_P sum_(k<nu_epsilon) M_k h_k d_(k+1). The bound by Gamma(A) follows separately from d<=1 and ARV10; it is not a mark-conditioned QVL estimate. The terminal term is kept, not canceled with a negative remainder.

For every eta>0, ARV15 immediately gives

\[
\boxed{\quad
\mathfrak H_A^\epsilon\{d_{k+1}\ge\eta\}
\le\frac{K_\epsilon(\delta)}\eta
\le\frac{6\delta}{\sqrt\epsilon\,\eta}.
\quad}
\tag{ARV16}
\]

This is a statement about all affinity loss at such prefixes, without a union over cores or a truncation of the query lifetime. It also controls a covariance functional for every pair of deterministic signed probes |f|<=A_f w and |g|<=A_g w. Entrywise monotonicity gives

\[
\frac{|f^{\mathsf T}(G_0-G_{H_{k+1}})g|}{V}
\le A_f A_g d_{k+1}.
\tag{ARV17}
\]

Thus its integral against H is at most A_f A_g K_epsilon(delta). No supremum over a random class of probes is placed inside this expectation. This is free covariance evaluated on the graph, not conditional covariance of spins attached to the sampled currents.

## 6. Compatibility with the original HLE lower tail

Only this section uses a critical collapse sequence. Adopt **the same prescribed H/IP-H sequence as HLE Section 6**: 0<delta_n->0, the original CR threshold Lambda_n=delta_n^(-theta) with fixed 0<theta<1, one fixed 1<p<2 with uniform ||xi_n||_(Lp(P_U,n))<=B_p, and initial events A_n whose original upper-crossing mass n_(A,n)=N_(1,n)(A_n cap C_n)>=n_0>0. This is an additional mass premise, not a conclusion for every possible bad scale. Necessarily n_0<=3.

Fix epsilon=n_0/12, 0<s<1/2 and 0<r<1. Let m_n->infinity be the same sequence-specific deterministic FQD cutoff inherited by HLE, with no growth rate. Its original selected class is

\[
J^0_{n,k}=\{k\ge m_n,\ v_k>0,\ \Psi_k<\delta_n^s\},
\quad k<\nu_{\epsilon,n},
\qquad
\mathfrak H_{A,n}^\epsilon(J_n^0)\ge\frac{3n_0}{8}-o(1).
\tag{ARV18}
\]

Here v_k is original conditional total variation and Psi is HLE's single supremum over both frozen post-answer source correlations of every permitted finite articulation-erasure core. The bound in ARV18 is HLE's proof-level surplus before weakening to n_0/4: lower stopping retains at least 3n_0/4 comparison crossing mass; the vanishing initial-reweight upper mass, paid source exclusion and FQD early loss give the displayed inequality.

The additional class

\[
J^{\rm ret}_{n,k}=J^0_{n,k}\cap\{d_{k+1}<\delta_n^r\}
\tag{ARV19}
\]

is predictable by ARV6. Its excluded affinity mass is at most
6 epsilon^(-1/2) delta_n^(1-r)=o(1). Hence

\[
\mathfrak H_{A,n}^\epsilon(J_n^{\rm ret})
\ge\frac{3n_0}{8}-o(1)-6\epsilon^{-1/2}\delta_n^{1-r}
\ge\frac{n_0}{4}
\quad\text{eventually}.
\tag{ARV20}
\]

The last step uses the positive n_0/8 surplus; it does not subtract a positive error from an already final n_0/4 lower bound and keep the same constant without justification.

HLE28 applies to every predictable class, including ARV19. With kappa=n_0/48 and Gamma_n(A_n)<=3, its first term is at most n_0/8. Combining with ARV20 proves

\[
\boxed{\quad
P_n\left(A_n\cap
\left\{\sum_{k<\nu_{\epsilon,n}}
 h_k\mathbf1_{J^{\rm ret}_{n,k}}>\frac{n_0}{48}\right\}\right)
\ge\left(\frac{n_0}{8B_p}\right)^{p/(p-1)}>0
\quad\text{eventually}.
\quad}
\tag{ARV21}
\]

Every contributing query is late, has both frozen source correlations below delta_n^s on every permitted core, and leaves

\[
V_w(H_{k+1})>(1-\delta_n^r)V.
\tag{ARV22}
\]

By ARV17 it also leaves every specified dominated signed covariance pairing within A_f A_g delta_n^r V of the original pairing. HLE's triangular-discrimination comparison gives the same accumulated standardized squared-difference conclusion sum_J T_k>n_0/24. No unstandardized squared-difference lower bound or microscopic kernel finite-energy bound is added.

The probability in ARV21 is the original P probability, not Q or a normalized affinity-loss law. It requires no auxiliary mismatch coin. Neither the location nor a useful count of these late queries is determined. The variance retained in ARV22 belongs to the whole remaining free graph; it need not be captured by the active odd block or by a legal terminal spin trial.

## 7. What is new, and the unpaid spin and FK interfaces

HLE8 already gives E_P d_(nu_epsilon)<=delta by domination by the original one-pair NS deletion budget. Consequently

\[
P\{d_{\nu_\epsilon}\ge\eta\}\le\delta/\eta.
\tag{ARV23}
\]

Combining ARV23 with HLE's positive original-P event already gives unweighted retained-variance consequences. Such a consequence alone is not counted as a new mechanism here. In particular ARV21 is a compatible corollary of the new weighted estimate, not a second independent research advance.

For comparison, under HLE's Lp assumption its conditional maximal tail gives
E(sup_k M_k)^p <= [2/(2-p)] B_p^p. Since sum a_k=d_(nu_epsilon)<=1, the old P budget and Holder alone give only the directly available bound

\[
E_P\sum_{k<\nu_\epsilon}M_k a_k
\le\left(\frac2{2-p}\right)^{1/p}B_p\,
\delta^{1-1/p}.
\tag{ARV24}
\]

Indeed conditional on U, P(sup sqrt Z>u)<=min(1,u^(-2)); integrating p u^(p-1) times this bound gives 2/(2-p), and E d^(p/(p-1))<=E d<=delta completes Holder. This comparison is not an optimality assertion about all old arguments. It identifies exactly the previously available weighted estimate which ARV11–16 replace by the linear K_epsilon(delta), with no initial Lp hypothesis needed for that linear budget itself. The new payment comes from QVL's ordinary variance loss under the **actual shifted Q histories**, not from a renaming of the old P mean or from a weighted root-occupation clock.

QVL's old-source-adapted coupling draws a fresh original spin field independently of the sampled record and a fresh free spin field on its deletion graph. It does not identify either field with spins conditioned on the sourced current sample. ARV15 and ARV22 preserve precisely that distinction. A positive conditional parity score has still not been converted to a positive legal residual-spin energy. Full free-variance retention does not produce the required source-sensitive numerator on the active odd block, remove an inverse source/history cost, or establish a Binder floor.

The separate NBB/FBR cost is the exact FK root-set completion logarithm under the finite-free root-mass law d nu_free=W_R d phi_free/chi_free. It is not the ordinary Gaussian variance loss on Q's current-deletion histories. QVL/ARV provide neither a comparison of those two random-geometry laws nor a bound for NBB's mixed outer-boundary/cut-edge covariance integral. No estimate here is adopted as a premise of NBB, and its actual bounded-positive-quantile target remains open. The full field-normalization, law-selection and conformal obligations are unchanged.

## 8. Exact sources, reading depth and roles

The fixed QVL intake commit is **7eda9250d4137e7fb19d04c4a293441e532de9d0**. Its 3.3.3 ENTRY blob is fc8a6baaf68d7325ab310dc3a6c2f6489c471d0f. Only the designated current QVL paragraph, LF35 in the retrieved LF1–75 excerpt, is adopted as navigation; its reported review label is not a new review by this author.

| Source | Exact immutable object | Actual reading and use |
| --- | --- | --- |
| [QVL](https://github.com/TheorySwampland/ising-model/blob/7eda9250d4137e7fb19d04c4a293441e532de9d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md) | Git blob 92af75752b294649c1f3054d5feccca2a93c0e18; 283 LF | Entire manuscript read, including QVL1–24, every unnumbered proof, critical passage, fresh-field distinction and attribution. QVL19 and its earlier-stop domain are the new quantitative input. Finite QVL12 is its source reconstruction, not an infinite-volume identity adopted here. |
| [OQ](https://github.com/TheorySwampland/ising-model/blob/7eda9250d4137e7fb19d04c4a293441e532de9d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-query-occupation-and-polynomial-core-cost.md) | Git blob 56bf5f8c5b2856e5e1f6776a33db1997c4bbb518 | LF1–114 read. Sections 1–2, OQ1–4, check the unchanged proper law, nominal policy, excluded separating answer and rooted containment. Later occupation/KL bounds are not new premises. |
| [KS](https://github.com/TheorySwampland/ising-model/blob/7eda9250d4137e7fb19d04c4a293441e532de9d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md) | Git blob 4a6364627a0be2342d4c55373f211c8c0470926e | LF1–73 read, including complete Section 2. Only its fixed finite-source current convergence and finite-deletion free-spin law interface are adopted through QVL/HLE. No source-scale uniform constants are imported. |
| [HLE](https://github.com/TheorySwampland/ising-model/blob/00f3793f368641bd326e46221a00b3a1157aa4fc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/late-source-hellinger-energy.md) | Published Git blob 8482d6bae9f1cc86594bcfed962887907de06da2; SHA256 50ed1c210c489de5c7615132590a3593bdcbfca79eb67b28c840eb857eeac32a; 21925 bytes / 437 LF | Sections 1–6 through LF402 read across the preceding report-scope check and this continuation, with Sections 3–5 fully reread for the exact affinity/UI/hazard identities. Local body matched the pinned published blob. HLE3–4,9,16–19,22,26,28 and the Section 6 surplus are used. No new independent HLE review is claimed. |

QVL's RC/XC finite component identities are reconstructed in the fully read QVL proof. Their complete older manuscripts/reviews, the QVL review, and the external ADS/other primary ancestry were not newly read in full for this combination. The adopted critical-input boundary is the explicitly read KS statement and QVL's fixed-prefix proof, not a fresh whole-primary-paper audit. The NBB comparison used only its existing local Sections 1–2 and 5–6; NBB is not a proof dependency.

current_frontier proposed ARV11–16 and the product-identity combination, wrote this manuscript, and is the sole author of this new combination. This author is also an HLE coauthor and the completed BMQ nonauthor reviewer; those prior roles create no independent review vote here. Root supplied the continuation task, naming/publication destination and source-interface checks, not a new proof step. No root authorship or author-side independent-review vote is claimed. A complete nonparticipant review of this exact frozen body remains required.

All mathematical work was analytic. No simulation, enumeration, numerical theorem check or formal proof checker was run. Source retrieval, hashes and file identity checks only bind the artifacts. No other unit, remote ref, or frozen batch85 body was modified.
