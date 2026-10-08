# Complete non-author review of residual covariance and predictable-cost fluctuations

Review date: 2026-10-08 UTC. Reviewer: occupied-proof-review, unit Ising 3.3.2. The manuscript is a new contribution by frontier_intake, with root's later mathematical contribution to the exponential fixed-scale moment passage. Root and branch_energy_audit supplied the separate residual-covariance target and seed-mean direction. This reviewer did not propose or derive RC6--RC15, the exponential strengthening or the manuscript. Earlier complete CK and DS reviews and earlier source reviews are disclosed as retained history, not counted as fresh full upstream audits in this task. The recent bounded AB-intake check did not certify RC's new argument and is not used as its proof.

**Verdict: PASS for RC1--RC15 under their expressly retained original-current and critical-source inputs.** I read the entire actual 203-LF author manuscript, reconstructed every displayed identity and inequality, and separately checked the fixed-R conditional and global moment passages. No necessary mathematical correction was found. Both susceptibility-scale budgets in RC15 remain unproved. No numerical experiment, coefficient search, current-count truncation or remote write was performed for this review.

## 1. Exact frozen subject and actual reading scope

The subject actually fetched is the revised author manuscript, not its earlier unpreserved version:

| Actual object | Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| RC revised raw manuscript | 8f51ed579ba27989877b12e75a523f0801a2b270 | 19202 /203 | c030b764db1747b2d20e7b16907242c5a095907a9d1e74d246c7026e604f17b5 |
| VC canonical | efe7657d54822b4c6b62abf35a541e13fc6df355 | 21238 /240 | b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd |
| SX canonical | 037aa29e1b389c023648ee979052c218202579df | 23559 /295 | f6e73ec51864c476da38e4ecebfd0e9b6f6e7d1153d4b43567c47463be198cff |
| CK canonical | e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6 | 35663 /352 | 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7 |

Each complete object was fetched and independently hashed. I freshly read all RC lines 1--203 and all VC lines 1--240. I freshly read SX lines 1--167 and 222--295, covering its source law, fixed-R mixture, potential and first-mean estimates, noncompact compensator construction and exact scope. Its lines 168--221 were located by headings but not newly read as a complete proof; the symmetric-resolvent and total-odd comparison there are not needed for the RC covariance identity. I freshly read CK lines 81--238, covering its complete stopping record, optional seeds, exact residual law, scalar two-visit proof and Gram bound. CK's earlier complete non-author review remains my historical source depth; the present task is not another complete 352-line CK reread.

The full-object digests in this table do not expand those reading ranges. I did not newly fetch or completely re-audit FM, SC, MS, MQ, HP, the infrared/critical-state primary literature or the ancestral proofs cited by SX/CK. Their explicitly retained theorem interfaces remain inputs. In particular the actual countable full-record convergence and Schwartz-source first-mean theorem are retained SX/MQ results, not inferred from a review label. The finite interfaces used by RC are independently reconstructed below from the texts actually read. No SMV theorem is a premise of this review.

The raw manuscript contains exactly fifteen complete displayed blocks and tags RC1 through RC15, in order. Its earlier 16114-byte /180-LF draft, computed identity 0ef3b5be93e7e675b57efe81b9a1b27539ea276b, is described by the author as unpreserved. I did not fetch or claim to read that historical draft or independently verify a revision map to it. The actual subject above is a substantive author revision, including root's exponential argument, and has been reviewed as a whole. An immutable blob is not by itself a path-publication receipt.

## 2. The precise finite law and the component filtration

Fix a finite loopless free zero-field ferromagnetic graph H, finite nonnegative couplings, a nonnegative observer g and a deterministic ordered set T of distinct geometric seeds. The law is a pair of independent original sourceless currents on H. A complete positive-union component retains its root even if isolated. In RC1, M sums the g-masses of the components meeting T, and S is the expectation of the sum of their squared masses:
\[
 M=\sum_C g(C){\bf1}_{C\cap T\ne\varnothing},\qquad
 S=E\sum_C g(C)^2{\bf1}_{C\cap T\ne\varnothing}.
\]
The expectation is outside that square-component sum; S is neither (EM)^2 nor the redundant initial seed-potential sum S_T from CK. Write mu=EM and Lambda for the weighted spin-covariance operator norm. The signed remainder is exactly mathfrak R=Var(M)-S. Its naming as a residual-covariance quantity does not assign it a sign.

Explore the seeds in their predetermined order. Reveal each newly reached COMPLETE component, with its internal record and both colors' zero crossing counts, and remove its vertex set. A later seed in a previously removed component is skipped. Product factorial weights factor across such a complete component: conditional on the whole previous history, the two unrevealed currents have the original independent vacuum law in the true induced vertex complement D_i. This induction is valid even though the discovered components are not independent under their unconditioned joint law. It does not require conditional FKG or monotonicity of a multihit event.

With X_i the newly discovered mass and m_i=E[X_i|F_{i-1}], singleton switching gives
m_i=sum_{z in D_i}g_z G_{D_i}(t_i,z)^2. Both quantities vanish at skipped steps. Each component meeting T is first discovered once and only once; hence M=sum_i X_i and S=E sum_i X_i^2. The whole finite seed list belongs to F_0, and the drift m_i is predictable. These facts justify the exact subsequent martingale calculation without changing the seed distribution.

## 3. Checking the inherited one-component estimate used in RC4

The precise retained input is the original double-vacuum event bound
P(t,z,w in one component)<=2G(t,z)G(t,w)G(z,w), with repeated labels included. I rechecked CK16--CK17's displayed reconstruction: for distinct z,w, let u=G(t,z), v=G(t,w), c=G(z,w). Finite couplings give c<1. Global flip symmetry makes E[sigma_t|sigma_z,sigma_w] linear; its squared norm is (u^2+v^2-2cuv)/(1-c^2). The retained HP hitting inequality bounds this norm by P(C_t hits {z,w}). Singleton switching and inclusion-exclusion therefore bound the three-visit event by [2cuv-c^2(u^2+v^2)]/(1-c^2), which is at most 2cuv. The diagonal cases use the exact singleton value. This uses the specific retained HP source identity, not an arbitrary extra-event switching or an assumed current-event correlation inequality.

For the single component at t_i, summing this event bound against g_z g_w gives a quadratic form of sqrt(g) G_D sqrt(g) at the vector sqrt(g_z)G_D(t_i,z). Its squared norm is the bubble m_i. Consequently E[X_i^2|past]<=2Lambda_g(D_i)m_i. Source restriction and ordinary GKS compare every entry of the nonnegative weighted covariance matrix with the full H matrix. A nonnegative Rayleigh vector therefore gives Lambda_g(D_i)<=Lambda; Loewner monotonicity is neither stated nor needed.

The separate Gram argument supplies m_i<=Lambda_g(D_i) even if g_{t_i}=0. Realize G_D(z,w)=<u_z,u_w> in spin L2, with ||u_t||=1. The positive operator sum_z g_z u_z u_z^* and sqrt(g)G_D sqrt(g) have the same nonzero spectrum. Evaluating the former at u_t gives the bubble. Thus 0<=m_i<=Lambda and E[X_i^2|past]<=2Lambda m_i are correct for all the permitted observers and skipped steps. Averaging the conditional first mean gives E A_*=mu. These are the credited RC4 facts, not new RC contributions.

## 4. Orthogonality, the exact signed identity and both constants

Let d_i=X_i-m_i. Since E[d_i|F_{i-1}]=0, for i<j the earlier d_i is F_{j-1}-measurable and E d_i d_j=0. Thus N=sum_i d_i=M-A_* has mean zero and
\[
 q=E N^2
   =\sum_i E(X_i^2-m_i^2)
   =S-s,\qquad s=E\sum_i m_i^2.
\]
No independence of increments is used. Since m_i^2<=Lambda m_i, one obtains 0<=s<=Lambda mu=u. Summing the one-component second-moment bound gives S<=2u and therefore 0<=q<=2u-s. In particular S=q+s is an equality, not an estimate of a different-component contribution. This verifies RC5 with its negative square-drift term.

Now put v=Var(A_*) and c=Cov(A_*,N). Because E N=0 and E A_*=mu,
Var(M)=v+q+2c. Subtracting S=q+s gives exactly
\[
 \mathfrak R=v+2c-s .
\]
This proves RC6 with the stated coefficient two and no missing mu^2 term. Although N has mean zero, A_* is a terminal predictable sum correlated with later or earlier martingale fluctuations; c is not automatically zero. Treating the entire A_* as F_0-measurable would be an error that the manuscript does not make.

Cauchy--Schwarz gives |c|<=sqrt(vq)<=sqrt(v(2u-s)). This proves both sides of RC7, with a nonnegative radicand because 0<=s<=u. For RC8, first
mathfrak R<=v+2sqrt(2uv)<=2v+2u, by (sqrt(v)-sqrt(2u))^2>=0. The right side is nonnegative and also bounds mathfrak R^+. Conversely,
mathfrak R>=v-2sqrt(2uv)-u>=v/2-5u, using 2sqrt(2uv)<=v/2+4u. Rearrangement gives v<=2mathfrak R+10u<=2mathfrak R^++10u. The constants two and ten are valid; no optimization is asserted.

The zero and one-seed checks are also correct. If g=0 or T is empty, all variables vanish. If mu=0, nonnegativity of X_i and their conditional expectations forces M,A_* and N to vanish almost surely even when Lambda is positive elsewhere. With a single deterministic seed A_*=mu is deterministic, s=mu^2, S=EM^2 and mathfrak R=-mu^2. Hence the positive part in RC8/RC15 is necessary to their claimed budget formulation; the manuscript does not assert general nonnegativity of this remainder.

## 5. Conditioning levels and unchanged original collision normalization

CK's original experiment samples four ordered physical marks with the same self-source and two original sourced currents, then conditions on all four marks joining. Parity cancellation never removes physical repetitions. Its conditional probability is normalized by delta_R=D_R/(2V_R^2). The residue lift matches marks and total-current categories; it does not make the original individual sourced colors vacuum on the remainder.

For a complete charge-zero stopping atom alpha, H is the graph with the queried EDGES deleted and all vertices retained. The mandatory core A includes a singleton when all four marks coincide. The record includes queried zeros and determines the deterministic query history. Complete charge cancellation leaves a vacuum residue field on H without a future-dependent extra conditioning event. Queried-zero support decorations give independent optional seed indicators conditional on alpha, with disjoint edge groups; they are independent of the residual vacuum total support. These are exactly the CK81--158 conditions freshly checked for this application.

Conditioning further on the entire realized geometric seed set T makes the finite graph and seed list deterministic and leaves that residual vacuum law unchanged. RC1--RC8 therefore apply separately at every positive-probability alpha,T atom. M is the mass of the union of residual components touching T, which equals the vertex mass of the original K under the total-support coupling. Its residual partition may contain many components even though the original E4 component is one component before the queried edges are removed.

The equality v_{alpha,T}=Var(A_*|alpha,T) in RC9 refers only to the remaining-current randomness. It is not Var(E[M|alpha]) and not the variance caused by drawing optional seeds at fixed alpha. RC6 is correspondingly a conditional identity at that fine level. Averaging the nonnegative inequalities in RC8 gives RC10 without changing the source, core or seed law. Lambda_alpha is fixed once alpha is fixed and does not depend on the optional-seed draw; a common upper bound is permissible throughout. There is no cancellation of the original delta normalization and no native first-color interpretation.

The separate SMV proposal is thus not required to prove RC10 or RC15. Even if a coarser seed-mean decomposition later uses RC's remainder, its additional mean-fluctuation term is not controlled by the present argument. I have not treated an unpublished SMV statement as an adopted theorem.

## 6. Fixed-R noncompact records and conditional moment passage

The actual critical scope is a fixed nonzero nonnegative Schwartz self-source f, observer g=f_R, and sufficiently large real R. At each fixed R, W_R=sum_z f(z/R) is finite and positive. Finite outer boxes use the original source restricted to their vertices. SX's retained MQ/CK construction supplies total-variation convergence of the whole original marked-category record, its compatible residue lift and its derived alpha,T pair on countable finite-record spaces. This is a countable mixture of finite-source laws, not an infinite source boundary imposed on one current.

For any fixed positive-probability limiting atom (alpha,T), the denominator of the conditional quotient tends to that positive probability. Joint TV therefore also gives conditional TV on that atom. A fixed extended record has a finite K, finitely many queried edges, a finite seed list and finitely many residual components reached from those seeds. Removing queried edges from the full original K record determines those residual components and their exploration order. A reached component cannot leave K, since original crossing counts vanish. No new infinite exterior vacuum sampling construction is assumed.

On each such record every further deletion is a fixed finite deletion. The prescribed free-domain covariances converge along the outer boxes. For a drift with a noncompact observer, its tail outside a finite set J is bounded by sum_{z outside J}f_R(z), since 0<=G_D(t,z)^2<=1. This summable tail is uniform in the box, residual domain and active seed. Truncating J then increasing it proves convergence of the full bubble and, because there are finitely many seeds on the record, convergence of A_{*,n}.

Fixing the atom fixes k=|T|. Trace gives Lambda<=W_R, each drift is at most W_R, and consequently A_{*,n}<=kW_R. Also M_n<=W_R, sum_i X_i^2<=M_n^2<=W_R^2 and sum_i m_i^2<=kW_R^2. Thus all squares and cross products defining RC3 are uniformly bounded on this atom. Conditional TV, pointwise record convergence and these bounds pass mu,S,s,q,c and v, so RC5--RC8 hold in the limiting conditional law. This is stronger than merely taking a nonnegative liminf, but it is justified at this fixed finite-k conditioning level.

RC11 is separately valid: A_*=M-N and (x-y)^2<=2x^2+2y^2 give E[A_*^2|alpha,T]<=2E[M^2|alpha,T]+4Lambda_alpha E[M|alpha,T]<=6W_R^2. Hence v_{alpha,T}<=6W_R^2. Since S>=0, mathfrak R^+<=Var(M|alpha,T)<=W_R^2. The deterministic bounds are uniform across the coarse atoms at this fixed R and permit averaging by TV plus finite-family truncation. They are not susceptibility-scale bounds.

For completeness, if one retains the exact Lambda_alpha rather than replacing it by a common W_R or L_R, its limiting use in RC10 is also legitimate. For a fixed alpha the weighted matrix entries converge and their squared absolute values are dominated by f_R(x)f_R(y), summable over x,y. Zero-extending the finite matrices therefore gives Hilbert--Schmidt, hence operator-norm, convergence. Their norms are at most W_R. Since 0<=mu_{alpha,T}<=W_R, the products Lambda_alpha mu_{alpha,T} are uniformly bounded by W_R^2 and pass in the same countable-family argument. Alternatively, as the manuscript explicitly permits, one may use the common bound throughout and need no limiting exact norm. This observation checks the passage's norm notation; it introduces no multihit comparison.

The recalled earlier coarse-cell proof of square UI is valid as stated. Select finitely many alpha,T cells carrying high probability; on those cells k is uniformly bounded, so A_* is uniformly bounded. Outside them RC11 bounds E[A_*^2 1_outside] by 6W_R^2 times the outside probability. TV makes that probability small. A global bare L2 bound alone would not give square UI; here the extra conditional-cell structure does. The revised exponential proof below makes this distinction still clearer.

## 7. Independent check of the new exponential strengthening

This step is a substantive addition supplied by root and integrated by the author. It was not established by the earlier bounded AB-intake check or by relabeling VC's old first-moment UI statement.

For every finite conditional graph the VC one-step proof gives
E exp((s-Lambda s^2)A_*-sM)<=1 for 0<s<1/Lambda, with the zero case treated separately. At the fixed R use the SAME deterministic W_R for every outer box and every alpha,T atom. Trace gives Lambda<=W_R. For s=1/(2W_R), replacing Lambda by W_R decreases the exponent since A_*>=0, and gives
\[
 E_n\exp(A_{*,n}/(4W_R)-M_n/(2W_R))\le1.
\]
This conclusion can also be obtained directly from the one-step second-moment estimate with upper bound W_R. It remains valid when a small box has zero restricted observer, in which case both masses vanish. Since 0<=M_n<=W_R pointwise,
e^{A_{*,n}/(4W_R)}
<=e^{1/2}\exp(A_{*,n}/(4W_R)-M_n/(2W_R)).
Averaging proves the second inequality in RC12, uniformly in outer n and without a seed-count moment.

Let p be any fixed finite positive real number. The tail coefficient
c_{p,K,R}=sup_{x>K}x^p e^{-x/(4W_R)}
tends to zero as K tends to infinity. Hence RC12 gives
sup_n E[A_{*,n}^p 1_{A_{*,n}>K}]<=e^{1/2}c_{p,K,R}->0.
This is uniform integrability of the p-th powers, equivalently after replacing a power threshold by its p-th root. It includes 0<p<1 and requires neither an Lp norm triangle inequality in that range nor integer moments.

To pass expectations, use a bounded continuous truncation of x^p. Its record-dependent value converges pointwise; countable-record TV and a finite-family argument pass its expectation. Remove the truncation by the preceding uniform tail bound. Nonnegative atom Fatou first bounds E e^{A_*/(4W_R)} by e^{1/2}, giving the corresponding limiting tail bound and finiteness. This proves RC13's actual p-moment convergence, not merely a liminf, at each fixed R.

Crucially, the bounded expectation of the exact boundary exponential does NOT assert its uniform integrability, and RC13 claims no convergence of its expectations. That boundary bound is passed only by Fatou. Nor is p allowed to grow with the outer box or R, and no p=infinity assertion is made. One can choose the common L_R=C_f chi_R instead, but the consequent factor exp(W_R/(2L_R)) is generally not bounded uniformly as R grows. Even the cleaner e^{1/2} bound in RC12 is for A_*/W_R, at the source-volume scale. It cannot be read as exponential control of A_*/chi_R.

The claimed additional second/cross-moment passage follows rigorously. M_n is bounded by W_R and converges on records; A_{*,n} has square UI, and its first powers also have UI. The tails of products M_n A_{*,n} are bounded by a constant times the first-cost tail, and N_n=M_n-A_{*,n} has square tails controlled by those of A_{*,n} and the deterministic W_R bound. Thus E M_n^2, E A_{*,n}^2, E M_n A_{*,n}, E N_n^2 and the corresponding means and variances converge. This supplements the conditional identities; it does not identify conditional variances with coarser variances.

All these operations keep R fixed before taking the outer-volume limit. There is no simultaneous growth of source scale and volume, no uniform rate in the random hole geometry, and no scale-uniform arm or mass assumption hidden in the UI argument.

## 8. Source-scale consequence and the gate that remains

The adopted SX inputs used here are the global potential bound and weighted Schur/GKS consequence Lambda_alpha<=L_R=C_f chi_R, together with the original SAME-SOURCE mean E_Qhat M_f,R<=C_f'chi_R. The portions freshly read show how noncompact observer tails and positive-source coefficients are retained; RC does not replace the source by a compact one while transferring its mean. No selected SQ sequence, power-law exponent or Binder lower anchor is required for the sufficiently large real-scale statements.

Conditional means average to the actual mass mean, so
E_{alpha,T}[Lambda_alpha mu_{alpha,T}]
<=L_R E_Qhat M_f,R<=C_f''chi_R^2.
This verifies RC14. Dividing both averaged RC8 bounds by chi_R^2 proves RC15 in both directions with constants independent of the permitted large R. The same proof restricts to any fixed deterministic scale sequence.

This is precisely an equivalence between E mathfrak R_{alpha,T}^+ and E Var(A_*|alpha,T), each measured at susceptibility squared. It is not a bound on either, and it is not automatically equivalent by itself to a full mass-square budget: fluctuations of conditional mass means across the coarser source/core/seed variables may still contribute. The covariance in RC6 has no sign and cannot be discarded. RC8 absorbs only the already controlled first-moment term u and leaves the conditional drift variance as a genuine unknown.

The single-seed negative remainder confirms the positive-part formulation, and the source-scale constants do not make that remainder universally nonnegative. Nothing here proves domain monotonicity of Gamma, a sign for the older averaged B, a complete-current event association inequality or an excessivity theorem. These are distinct objects and unresolved routes.

A future positive conditional mass or total-odd lower quantile would still be conditional on physical E4. Returning to the original unconditioned experiment retains delta_R=D_R/(2V_R^2). RC does not establish a native first-current component event, native capacity, a positive critical Binder amplitude or the full non-Gaussian conformal scaling limit. The original target remains open.

## 9. Final verdict, attribution and freeze boundary

The finite orthogonal identity, both RC8 constants, the distinction between residual components and the original joined component, the alpha,T conditioning level, the fixed-atom moment quotient passage, the global exponential p-moment UI and the two-way critical budget comparison all pass independent reconstruction. The argument applies to the stated original laws and retained Schwartz-source inputs without using SMV as a premise or treating a prior author review as proof.

Root's exponential contribution is mathematical, not a cosmetic edit or independent review. The frontier author's remainder/covariance identity and conditional variance comparison are likewise author contributions. This report is the separate non-author check of their complete revised actual raw manuscript. Historical unpreserved drafts have not been fabricated as objects, and no later canonical manuscript or binding has yet been examined in this report.

At this raw-review freeze, the actual RC author manuscript and all frozen inputs remain unchanged. No remote review object, tree, commit, ref, path or Forum entry was written during this task. The complete review is frozen in memory for the coordinator. A subsequent canonical version requires a separate complete read and exact change check before this verdict can be bound to its full bytes.

## 10. Complete canonical reread and exact final binding

After the raw-review freeze I actually fetched and read the entire 203-LF canonical and the entire 92-LF binding. The preceding raw review is retained as an exact 23381-byte /147-LF prefix, ending with its original LF: SHA-256 81a39f808ef5462ec1f8131f4ddbfe67b69f4583ce9f59e0975602c3044d677b, computed Git identity b402c6d4a15811d2ffe0b0f7d8ab848dbf69f06a. This prefix was not separately stored as an actual object by this reviewer. Its historical final paragraph about an unread later canonical remains unchanged and is superseded only for the exact objects checked here.

| Newly read actual object | Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| RC final canonical | 8406b5d4be7b8753c5e75cc3c22d8ae6aa3b0fd1 | 20327 /203 | 717f84cb2b041477cdff6d714dcf28456f62830b98426d00cc4e3e31831a2bbb |
| Complete canonical binding | fbf28456ecd7316d9a12767e23e087667246c4a6 | 9586 /92 | 849e64392ff553c48ea2e5c5c427f65d8d9d65f10ca1ec74a3d2e4a132188659 |

I independently recomputed both full identities and executed all five forward replacements and their reverse operations. Every source phrase occurs exactly once, each replacement appears once in the canonical, and the actual raw line numbers are precisely 3, 193, 195, 197 and 203 as declared. Forward transformation reproduces the full actual canonical bytes. Reversing all five changes restores the full actual revised author manuscript, 19202 bytes /203 LF, SHA-256 c030b764db1747b2d20e7b16907242c5a095907a9d1e74d246c7026e604f17b5 and Git blob 8f51ed579ba27989877b12e75a523f0801a2b270. These are my computed equalities, not reliance on success flags contained in the binding.

The first replacement retains frontier_intake's covariance/variance contribution and root's subsequent exponential contribution, distinguishes author-side checks from the separate review, and adds the review/source-index navigation. The three middle changes only append links to the exact VC, CK and SX source texts already identified. The final replacement preserves the original freeze paragraph as historical text, adds the actual revised-author preservation record, credits root's later complete read as coauthor-side, and explicitly keeps the first 180-LF draft outside the set of actual saved objects and adopted premises. I did not independently witness the historical 06:55:56 and 07:08:54 actions; they are the author/coordinator records now accurately attributed in the canonical. My actual immutable-object reads and hash checks establish the text identities reviewed here.

All fifteen complete mathematical display blocks are byte-identical between the actual revised raw and canonical, and the full tag sequence RC1--RC15 is identical. Exact full-text reversal shows there is no hidden change outside the five stated paragraphs. The complete reread confirms that definitions, graph/source assumptions, conditional laws, coefficient constants, moment ranges, limiting order and open-budget qualifications are unchanged. This 203-LF raw-to-canonical transformation is prose-only. It must not be confused with the earlier substantive 180-to-203-LF author revision adding the exponential UI argument, which is a distinct history and whose unsaved first text was not fetched or reconstructed by this reviewer.

The author's former full VC review and earlier scalar/Gram contribution remain explicitly disclosed. Root's SX authorship and the RC writer's older WX/WQ/SO roles and SX review remain source-history statements, not additional independent certifications by the present reviewer. My actual fresh scope remains the table and ranges in Section 1, plus this full canonical and binding read; no additional primary-paper audit, VC-source replacement or SMV theorem adoption has occurred.

In the final mathematical text, the signed remainder still belongs to the residual graph conditional on both alpha and T; it is not obtained by treating the original E4 component as a single residual component. The unknown conditional drift variance is not replaced by its first mean, and coarser conditional-mean fluctuations are not removed. The new positive-p moment convergence remains an outer-volume statement at fixed R, obtained from the common trace-scale exponential bound. Only Fatou is asserted for the exact boundary exponential itself. Neither its expectation convergence nor susceptibility-scale exponential UI is claimed. RC15 remains a two-way equivalence of two unproved scale budgets with the separately controlled first-moment allowance.

Final verdict: PASS, now bound to the complete actual canonical 8406b5d4be7b8753c5e75cc3c22d8ae6aa3b0fd1. No necessary mathematical or source-scope correction was found. The proposed main and review paths are work/residual-covariance-and-cost-fluctuations.md and work/review-residual-covariance-and-cost-fluctuations.md; the binding points to input/batch46-source-index.json. This check identifies actual immutable objects and planned navigation, not a later committed publication receipt. At this final-review freeze no remote write has been performed in the RC review task, and no prefix object has been separately created. The complete final text remains in memory pending a specifically scoped storage authorization. The original non-Gaussian conformal-limit problem remains open.
