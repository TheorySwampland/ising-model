# Residual covariance and predictable-cost fluctuations

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution by frontier_intake, with a subsequent mathematical contribution from root to the fixed-R passage. Root and branch_energy_audit proposed a separate seed-mean/residual-cloud-covariance decomposition and asked for an independent precheck. While checking that proposal, this writer derived the covariance identity and quantitative comparison below with the established VC predictable cost. After the first author draft was frozen, root supplied the simpler uniform exponential-cost argument, which this writer independently reconstructed and integrated in this revised draft. These are author contributions, not non-author reviews. The separately authored root/branch SMV manuscript is neither modified nor used as a theorem premise. At the author freeze, separate non-author review was still required. The complete non-author raw review was subsequently frozen by occupied_proof_review; see the separate [complete review and final binding](review-residual-covariance-and-cost-fluctuations.md). The exact canonical navigation/storage map and full author text are preserved in the [batch46 source index](../input/batch46-source-index.json).

The comparison identifies the positive residual-covariance budget with the conditional variance of the NONREDUNDANT predictable cost, up to an already controlled first-moment term. It proves neither budget. The new exponential argument also proves passage of every fixed finite positive cost moment at each fixed R; this is not a susceptibility-scale moment bound. The original source law, collision normalization and finite-scale limiting order are unchanged.

## 1. Finite original vacuum law and definitions

Let H be a finite loopless free zero-field ferromagnetic Ising graph with finite nonnegative couplings. Fix a nonnegative observer g, a deterministic finite set T of distinct geometric seeds, and a fixed order of those seeds. Sample two independent original sourceless currents in H. Let their complete positive-union components be C, including isolated vertices, and put
\[
 \begin{gathered}
 M=\sum_C g(C){\bf1}_{\{C\cap T\ne\varnothing\}},\qquad
 \mu=E_H^{00}M,\qquad g(C)=\sum_{z\in C}g_z,\\
 S=E_H^{00}\sum_C g(C)^2{\bf1}_{\{C\cap T\ne\varnothing\}},\qquad
 \mathfrak R=\operatorname{Var}_H^{00}(M)-S,\\
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H\operatorname{diag}(\sqrt g)\|,
 \qquad u=\Lambda\mu .
 \end{gathered}
 \tag{RC1}
\]
These components are those of the fixed vacuum graph H. When applying the result to CK below, H is the edge-deleted RESIDUAL graph conditional on its stopping record. Its components must not be replaced by the original collision component K; on physical E4 that original component is already one joined component.

Explore T in the fixed order as in VC. At step i, skip a seed already covered by previous components. Otherwise let D_i be the true induced complement of the previously exposed vertex sets, expose the complete residual component C_i of the new seed t_i, and set
\[
 X_i=g(C_i),\quad
 m_i=E[X_i\mid\mathcal F_{i-1}]
     =\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2,\quad
 A_*=\sum_i m_i,\quad N=M-A_*.
 \tag{RC2}
\]
At a skipped step X_i=m_i=0. The initial sigma-field contains the whole deterministic seed list. Every discovered component is counted once, so M=sum_i X_i and S=E sum_i X_i^2. Write
\[
 s=E\sum_i m_i^2,\qquad
 v=\operatorname{Var}(A_*),\qquad q=E N^2,\qquad
 c=\operatorname{Cov}(A_*,N).
 \tag{RC3}
\]
All variables here are finite-graph square-integrable. This note uses s for the expected square-drift sum and q for the martingale error variance, not for any fourth-cumulant response.

The necessary VC facts can be reconstructed in a few steps. Complete-component current factorization, including all zero crossing counts, leaves exactly two fresh vacuum currents in each induced complement. Singleton switching gives the conditional mean m_i. The credited original double-vacuum two-visit inequality
P(t,z,w connected)<=2G(t,z)G(t,w)G(z,w), with repeated labels included, gives
E[X_i^2|past]<=2Lambda m_i. Ordinary GKS under deletion and a nonnegative Rayleigh vector compare every residual weighted covariance norm with Lambda; no Loewner monotonicity is assumed. The Gram representation G(z,w)=<u_z,u_w>, ||u_z||=1, gives B_g^D(t)=<u_t,(sum_z g_z u_z u_z^*)u_t><=Lambda_g(D). Thus
\[
 0\le m_i\le\Lambda,\qquad
 E[X_i^2\mid\mathcal F_{i-1}]\le2\Lambda m_i,\qquad
 E A_*=\mu .
 \tag{RC4}
\]
The exact two-visit and complete-component proofs are retained VC/CK inputs, with their source scope stated in Section 6. No conditional FKG or multihit domain monotonicity is introduced.

## 2. Exact orthogonal decomposition

The centered increments X_i-m_i are orthogonal martingale differences. Therefore
\[
 EN=0,\qquad
 q=E N^2
   =\sum_iE\{\operatorname{Var}(X_i\mid\mathcal F_{i-1})\}
   =S-s,\qquad
 0\le s\le\Lambda E A_*=u,\quad 0\le q\le2u-s .
 \tag{RC5}
\]
The equality S=q+s is exact; the bound S<=2u follows by summing RC4. In particular it is the single-component estimate summed over FIRST discoveries, not a seed union bound involving the old redundant S_T.

Since M=A_*+N and EN=0, expansion of its variance and subtraction of S=q+s give the new identity
\[
 \boxed{\quad
 \mathfrak R=v+2\operatorname{Cov}(A_*,N)-s .
 \quad}
 \tag{RC6}
\]
Neither the covariance nor mathfrak R is assigned a sign. Cauchy--Schwarz supplies c^2<=v q, hence the somewhat sharper two-sided comparison
\[
 v-s-2\sqrt{v(2u-s)}
 \le\mathfrak R
 \le v-s+2\sqrt{v(2u-s)} .
 \tag{RC7}
\]
The radicand is nonnegative because 0<=s<=u.

The following simpler bounds are convenient for scale budgets:
\[
 \boxed{\qquad
 \mathfrak R^+\le2v+2u,\qquad
 v\le2\mathfrak R^++10u,
 \qquad \mathfrak R^+=\max(\mathfrak R,0).
 \qquad}
 \tag{RC8}
\]
Here is a separate check of both constants. RC6 and RC5 give
mathfrak R<=v+2sqrt(2uv), and the square (sqrt(v)-sqrt(2u))^2>=0 gives 2sqrt(2uv)<=v+2u. The resulting upper bound 2v+2u is nonnegative, so it also bounds mathfrak R^+. Conversely,
mathfrak R>=v-2sqrt(2uv)-u. The square (sqrt(v/2)-sqrt(4u))^2>=0 gives 2sqrt(2uv)<=v/2+4u, hence mathfrak R>=v/2-5u. Rearranging and replacing mathfrak R by its larger positive part gives the second RC8 inequality.

Zero cases are harmless. If g=0 or T is empty, all quantities vanish. If mu=0, nonnegativity gives every X_i and m_i zero almost surely, so RC5--RC8 are zero identities even if Lambda>0 elsewhere in the graph. For a single deterministic seed, A_*=mu is deterministic, s=mu^2, and S=EM^2, so mathfrak R=-mu^2. This confirms that the statement must concern the positive part; no general nonnegative covariance remainder is claimed.

## 3. Conditional use in the unchanged CK experiment

On a finite original sourced graph, use the exact same-source collision-conditioned law of CK, with all four ordered physical marks and both original sourced currents unchanged. Let alpha be its complete charge-zero stopping record. Conditional on alpha, the graph H deletes the queried edges, the mandatory core is A, and the optional seeds are independent Bernoulli vertices drawn independently of the residual original double-vacuum total support. Retain A={x} and the singleton seed when all four physical marks coincide.

Condition further on the complete realized geometric seed set T, including A. This makes H,T,g deterministic for RC1--RC8. The equality with the CK law concerns total support/category records; it does not identify the restrictions of the original two sourced colors with vacuum colors.

For each such positive-probability atom define mu_{alpha,T}, S_{alpha,T}, mathfrak R_{alpha,T}, v_{alpha,T} and the remaining quantities by RC1--RC3 using that conditional residual law. In particular
\[
 v_{\alpha,T}
 =\operatorname{Var}(A_*\mid\alpha,T),\qquad
 \mu_{\alpha,T}=E[M\mid\alpha,T].
 \tag{RC9}
\]
Their RC6 identity is within the remaining-current randomness. It is not the variance of the alpha-only conditional mean and not the variance caused by the independent optional seeds. Those separate randomness levels may be decomposed afterward, but are not silently combined here.

Averaging RC8 over the actual joint law of alpha,T gives
\[
 \begin{split}
 E_{\alpha,T}\mathfrak R_{\alpha,T}^+
 &\le2E_{\alpha,T}v_{\alpha,T}
       +2E_{\alpha,T}[\Lambda_\alpha\mu_{\alpha,T}],\\
 E_{\alpha,T}v_{\alpha,T}
 &\le2E_{\alpha,T}\mathfrak R_{\alpha,T}^+
       +10E_{\alpha,T}[\Lambda_\alpha\mu_{\alpha,T}].
 \end{split}
 \tag{RC10}
\]
Lambda_alpha is the residual weighted covariance norm before seed exploration and is independent of the optional-seed draw once alpha is fixed. A deterministic common upper bound may replace it. No alternative law on cores, seeds or sources is chosen.

## 4. Fixed-R actual critical passage

Take a fixed nonzero nonnegative Schwartz self-source f and observer g=f_R in the prescribed critical free model; compact smooth self-sources are included. Fix sufficiently large real R first, W_R=sum f_R<infinity, and then exhaust by free outer boxes with the source restricted to each box. The original CK/SX marked-category law, its compatible residue lift and the derived pair (alpha,T) converge in total variation on their countable record spaces. The complete K record determines all reached RESIDUAL components after the queried edges have been removed.

For each fixed positive-probability atom (alpha,T), its finite seed count k=|T| is fixed. Each complete residual record uses finitely many edges and vertices. Free covariances on each fixed deleted domain converge; the bubble observer tail is at most sum_{z outside J}f_R(z), uniformly in the domain and outer box. Thus every drift and A_* converge pointwise on each extended record. Also A_*<=kW_R in every outer box on this atom, since every drift is at most the weighted covariance trace W_R. The mass is at most W_R and the square-component sum is at most M^2<=W_R^2.

Joint record TV and division by this fixed positive atom probability therefore pass ALL conditional moments in RC3, not only first moments: on that atom A_*, N, their products and the finite square-drift sum have deterministic bounds depending on k and W_R. The conditional mean and variance, the same-component square sum, and RC5--RC8 consequently hold in the actual critical conditional law. This conditional finite-k argument requires no postulated infinite exterior current sampling law and no unproved global square uniform integrability.

There is a useful further boundedness check for averaging these conditional quantities. Finite VC gives, even conditional on alpha,T,
\[
 E[A_*^2\mid\alpha,T]
 \le2E[M^2\mid\alpha,T]
       +4\Lambda_\alpha E[M\mid\alpha,T]
 \le6W_R^2 .
 \tag{RC11}
\]
The same bound passes on every positive atom. Thus 0<=v_{alpha,T}<=6W_R^2, while 0<=mathfrak R_{alpha,T}^+<=Var(M|alpha,T)<=W_R^2. Countable-family bounded convergence now passes their averages and RC10. Constants here may depend on the fixed R; this stage is not a scale estimate.

The first frozen draft also obtained global square UI from this conditional information: restrict to finitely many (alpha,T) cells, where k is bounded and A_*<=k_max W_R; on the complement RC11 bounds the squared expectation by 6W_R^2 times its probability. That argument is valid, but root subsequently observed a shorter and stronger route directly from VC's already proved finite exponential inequality.

Here is the complete new argument. W_R>0 is deterministic at the fixed R and dominates every finite conditional weighted covariance norm by the trace bound. In VC's finite exponential use the COMMON bound L=W_R and parameter 1/(2W_R). This gives, before averaging or after averaging the actual alpha,T law,
\[
 E_n\exp\!\left\{\frac{A_{*,n}}{4W_R}
                    -\frac{M_n}{2W_R}\right\}\le1,
 \qquad
 \sup_n E_n e^{A_{*,n}/(4W_R)}\le e^{1/2}.
 \tag{RC12}
\]
The second inequality follows pointwise from 0<=M_n<=W_R. To check the substitution, the original finite exponent is (s-Lambda s^2)A_*-sM. Replacing Lambda by its larger deterministic bound W_R only decreases that exponent since A_*>=0. With s=1/(2W_R), s-W_Rs^2=1/(4W_R). The zero-source case was handled earlier and requires no division.

For each fixed finite real p>0, x^p 1_{x>K}<=c_{p,K,R} exp(x/(4W_R)), where c_{p,K,R}=sup_{x>K}x^p exp(-x/(4W_R)) tends to zero as K tends to infinity. Thus RC12 gives uniform integrability of A_{*,n}^p over the OUTER boxes at this fixed R. Pointwise convergence on complete finite records, countable-atom TV and bounded truncation then yield
\[
 E_n A_{*,n}^p\longrightarrow E A_*^p<\infty
 \quad(0<p<\infty,\ R\hbox{ fixed}),\qquad
 E e^{A_*/(4W_R)}\le e^{1/2}.
 \tag{RC13}
\]
For the moment limit, first truncate the cost at a fixed threshold, pass the bounded record statistic and then remove the threshold using the just proved UI and Fatou's bound for the limiting tail. The boundary exponential inequality itself uses nonnegative atom Fatou; no uniform integrability of that exact boundary exponential is asserted. Since M_n is uniformly bounded and converges on records, the same reasoning also passes the global second/cross moments of M_n,A_{*,n},N_n and their variances. It supplements, rather than replaces, the conditional identities above.

The norm-scale alternative L_R=C_f chi_R gives E_n exp(A_{*,n}/(4L_R))<=exp(W_R/(2L_R)); this too is uniform in outer n at fixed R, but its right side need not be uniform in R. Even RC12 normalizes A_* by W_R, typically of order R^3, not by chi_R. Neither argument proves an O(chi_R^2) cost square or a new scale-uniform positive quantile. The earlier VC/SX proofs correctly used the global 6W_R^2 bound only for first-moment UI and nonnegative Fatou. This new consequence of their separate finite exponential inequality does not turn that old bare L2 bound into square UI or alter a frozen proof.

All limiting statements in this section hold at fixed R. In particular no source-uniform arm bound, random-hole convergence rate uniform in R, or simultaneous large-source/outer-volume limit is asserted.

## 5. Actual scale-budget consequence and its remaining gap

SX supplies a deterministic uniform spectral bound Lambda_alpha<=L_R=C_fchi_R in finite outer boxes and the actual limiting law, as well as E_{\widehat Q_R}M_{f,R}<=C_f'chi_R. Conditional means average back to this same mass mean. Hence
\[
 E_{\alpha,T}[\Lambda_\alpha\mu_{\alpha,T}]
 \le L_R E_{\widehat Q_R}M_{f,R}\le C_f''\chi_R^2.
 \tag{RC14}
\]
One may avoid defining any limiting conditional spectral norm by using L_R throughout RC4--RC10; the identities do not require the constant to be sharp.

Combining RC10--RC11 and RC14 proves equivalence of the following two uniform budgets over all sufficiently large real R, or over any fixed deterministic scale sequence:
\[
 \sup_R\frac{E_{\alpha,T}\mathfrak R_{\alpha,T}^+}{\chi_R^2}<\infty
 \quad\Longleftrightarrow\quad
 \sup_R\frac{E_{\alpha,T}\operatorname{Var}(A_*\mid\alpha,T)}
                    {\chi_R^2}<\infty .
 \tag{RC15}
\]
BOTH remain open. This is an equivalence between the residual covariance gate and the remaining-current fluctuations of the actual nonredundant drift. It is not a new bound on either of them.

The identity also locates why an exact first mean or a controlled martingale error does not solve this gate. RC6 retains the variance of the predictable cost and its correlation with the martingale error. Discarding that covariance without a sign theorem would change the problem. Conversely its Cauchy--Schwarz control gives only the additive scale comparison RC8. It does not convert E A_* of order chi_R into a square-moment budget.

The separate root/branch seed-mean decomposition asks also for fluctuations of the coarser conditional mass mean across alpha. This note does not remove that additional budget, and its proof needs no unpublished seed-variance theorem as a premise. Even if both required mass budgets were later proved, the resulting total-odd lower quantile would be conditional on E4; unconditioning retains delta_R=D_R/(2V_R^2). No native individual-current component, capacity, Binder amplitude or conformal-limit conclusion is proved.

## 6. Exact sources and author boundary

The finite source is the fully read VC canonical, actual blob efe7657d54822b4c6b62abf35a541e13fc6df355, 21238 bytes /240 LF, SHA-256 b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd. Its original two-visit/Gram inputs and full complete-component factorization are credited, not claimed as new here. This writer completed its full separate review and had supplied the disclosed earlier scalar/Gram check. RC5 uses its exact orthogonal finite identity, including the negative square-drift term. See [VC](predictable-vacuum-seed-cost.md) for the unchanged finite theorem.

The exact CK conditional source is e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, 35663 bytes /352 LF, SHA-256 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7. Its complete mathematical body was read and reconstructed during the VC/SX work; its two canonical provenance paragraphs were compared with the fully read raw. Repeated marks, the all-coincident root, total-category residue lift, conditional optional-seed independence and true edge-deleted complement are the unchanged inputs. See [CK](same-source-stopping-core-cloud.md).

The scale and noncompact-source input is the fully read SX canonical, actual 037aa29e1b389c023648ee979052c218202579df, 23559 bytes /295 LF, SHA-256 f6e73ec51864c476da38e4ecebfd0e9b6f6e7d1153d4b43567c47463be198cff. Root authored it and this writer completed its full review, explicitly disclosing older WX/WQ/SO authorship and the isolated preliminary check. Its compact/noncompact record passage, global potential bound, original mean and bubble-tail arguments are retained with those source scopes. No fresh audit of all their primary-paper ancestry is claimed. See [SX](schwartz-self-source-mass-budget.md).

The frontier_intake contributions here are RC6--RC8, their conditional/critical connection RC10--RC11 and RC14--RC15, and the conditional finite-k/coarse-record argument in Section 4. Root subsequently contributed the uniform exponential argument leading to RC12--RC13; this writer independently reconstructed it and its exact UI/moment scope. Root's earlier request and the concurrent root/branch definition of the residual covariance target are also credited. This author note must not be represented as its own non-author review, nor should its extra covariance identity or moment-passage result be silently inserted into the separately authored SMV manuscript.

The first frozen author draft remains unchanged in memory: 16114 bytes /180 LF, SHA-256 115d119a5cc68b89c69cd8a91b5c9c0d35dc8a8636bf2e621c0eb27ebc9339a6, computed Git identity 0ef3b5be93e7e675b57efe81b9a1b27539ea276b. That computed identity is not an actual stored object. The present version is a substantive author revision adding root's exponential argument, not a prose-only canonical binding. The complete exact replacement record is retained separately; the first draft is not silently overwritten.

No numerical graph search, current truncation, simulation, repository/path edit, tree/commit/ref action, Forum message or remote write was used to derive this manuscript. At this revised freeze the complete draft exists only as a string, has not been independently reviewed and has not been remotely preserved. Any later specifically authorized immutable-object preservation, necessary revision, canonical binding and review are separate records. The original critical non-Gaussian conformal-limit goal remains open. These are historical freeze statements: the exact revised author text was later saved, by specifically scoped one-object authorization, as actual blob 8f51ed579ba27989877b12e75a523f0801a2b270 (19202 UTF-8 bytes /203 LF, SHA-256 c030b764db1747b2d20e7b16907242c5a095907a9d1e74d246c7026e604f17b5), with author-side complete readback at 2026-10-08 06:55:56 UTC. Root subsequently read the complete actual manuscript at 07:08:54 UTC as a substantive coauthor; that is not another independent review. The first 180-LF draft remains only a reported historical unsaved string, not an actual object or adopted premise.
