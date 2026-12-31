# B47 complete independent recovery review

Reviewer: /root/batch45_review_recovery; unit Ising 3.3.10.
Intended own-unit path: msg/batch47-boundary-bfs-critical-thermal-recovery-review.md.

## 1. Disposition, independence, and replacement scope

**Scoped PASS, zero mathematical R1.** This is a new complete review of the byte-identical B47 v2 package after the local execution outage. I freshly read and reconstructed every BE0–BE19 section, every BE1–BE29 displayed claim, Appendices A/B, all unnumbered arguments and degeneracies, the entire original source serialization including all raw formation material, and the whole freeze. The positive event identified in BE18 is unproved; original RI macroscopic response positivity and the distinct full non-Gaussian conformal-field objective remain OPEN.

I had no B47 formation, discussion, or proof-advice contribution. Root and the author are coformers and have zero independent votes. This is the same independent reviewer as the inaccessible earlier B47 review: the new artifact replaces that earlier artifact for a recoverable reception workflow; it does not create a second independent person or stack a second active vote. No earlier PASS, B46 vote, root judgment, or author judgment is used in place of the reconstruction below.

The old B47 review's identity is historical: 36299 B /291 LF, blob 6a3ca6fcd03072443c1b0e6bc1b25ea2fa321cb1, SHA256 0e5a28af23747efc6aa8d0d34254d30270ec5749f62e1302cdd94204e3cf099d; my actual earlier complete postwrite read was 02:51:44 UTC. The old handoff was 18533 B/375 LF, blob 3cf7c09cafb0edab3ad528ff460c02bfba28e0f6, SHA256 35c85ea9fd30ee4e7e6be3da3c8be2d2dcdf93d1019668b02c97c8800b25d9b7. It was written, but my own complete postwrite read did not finish before execution went offline. Root reports actual earlier complete reads of those two objects; author reception never occurred. Neither old original is reconstructed from summaries or embedded as fabricated raw text here.

## 2. Exact recovered inputs and actual new reading chronology

All dates below are 2026-10-13 UTC. These are complete GitHub fetch_blob returns from TheorySwampland/ising-model, not excerpts inferred from hashes. I independently recomputed UTF-8 byte count, LF count, Git blob SHA-1, and SHA256 in pure JavaScript; all original identities match. The routines also match standard "abc" digest vectors.

| Original | Bytes / LF / characters | Blob | SHA256 |
|---|---|---|---|
| post46-boundary-bfs-critical-thermal-candidate-v2.md | 24600 /470 /15025 | 64bab32332888b7395332d18c03a7eac872ca520 | 0eee1b7e82e1d158641aa467a211b12edc0874e248bd982131786bb0fcc0fec6 |
| post46-boundary-bfs-critical-thermal-source-record-v2.json | 25511 /217 /24710 | c26f27d4fd08e3b49a3a6891e39dc58747d1e48d | bb0c66d1b1ad3769378e72a738f0b682413ebe101bc616750f46e4293f6c1790 |
| post46-boundary-bfs-critical-thermal-author-freeze-v2.json | 5606 /82 /5606 | b6a45c18f2f686c62bb126b58fdf8d8908d4c879 | 1a1b3e63be1b11b7fb1bf881fd967791655299e36d86338778c74b9a820b3421 |
| NEW root recovery receipt | 4356 /56 /4344 | c8b2e7add96f809df69afe0e8a81821da4ca5ced | 0bc35519913d2c7a2a4d009eb03571b6bbb893acc4198aeb5c0306cfeaf9625d |

Main: actual LF1–235 read at 03:20:52, LF236–470 at 03:20:58; complete 03:20:58. Source: actual original characters [0,12500) at 03:22:13 and [12500,24710) at 03:22:16; complete 03:22:16, including its escaped raw bodies and every metadata/amendment field. Freeze: all 82 LF at 03:23:06. Complete independent reconstruction and raw identity checks were finished and reported at 03:24:09. Only afterwards did I fetch and read the NEW root recovery receipt in full, at 03:24:50.

The mirror is the same blob according to the author freeze; reading the common content is not two proofs. No fresh offline filesystem mirror-path inspection is claimed. The source records three author-side v1-to-v2 goal-scope wording changes at LF9/270/437, with no mathematics changed; I read every replacement now. The earlier actual v1/v2 comparison was at 02:44:23 in my original review; I do not claim a new whole-v1 intake. Superseded v1 material and recovery intermediates are not the reviewed package.

## 3. BE0–BE2 and Appendix A: original objects and finite thermal comparison

The model is original zero-field nearest-neighbor Ising at beta_c(Z^3), free finite-volume domain limits, the complete Gaussian for every real R>=1, and ordinary RI with g=(-Delta)^(-1). No exponent, pristine-graph replacement, M-matrix claim, or background-response monotonicity is added. BE1's induced path x-a-b-y has G(x,y)=t^3 and final retained loss 2 z_x z_y t^3. In either deletion order the first deletion disconnects the endpoints without an occupied predecessor; the second has degree one and zero retained response/thermal derivative. Adaptive future source coefficients do not alter the degree-one integration. The claim is a finite-graph obstruction, not a counterexample to full-lattice RI positivity.

Here is my reconstruction of the nontrivial Appendix A constants. Integrating sigma_v gives delta(s)=F(t)/D(t), D=sum_even t^|A|<sigma_A>, 1<=D<=q_d, and F=sum_even,|A|>=2 t^|A| C_A with C_A=Cov_K(U^2,sigma_A)>=0. Positivity follows termwise from GKS with nonnegative source coefficients.

For the coefficient inequality, use two independent replicas and tau=sigma sigma'. The covariance for sigma_x sigma_y and sigma_A is twice the expectation of 1_{tau_x!=tau_y}1_{tau_A=-1} times the conditional sigma product. On those events the two tau-domains have odd portions of A and conditional independent Ising laws with couplings 2J. The odd-star current union bound on each domain gives a sum of products G(x,a)G(y,b) with a,b on opposite tau-domains. The replica representation of the corresponding pair covariance has the same factor 2. Each unordered cross-pair is counted once, not twice. Repeated labels are canceled in the spin products; x=y contributes zero. Summing over ordered x,y with z_x z_y>=0 gives C_A<=sum_{unordered pairs in A} C_ab. Therefore t^2 A_2<=F<=t^2 q_(d-2) A_2.

Write F=a t^2+b t^4+c t^6. Counting how often each pair appears gives b<=binom(d-2,2)a, and c<=a when d=6, otherwise c=0. For a>0, tF'/F increases with c, and its derivative with respect to b has the sign of a-c t^4>=0. Replacing coefficients by their allowed maxima gives tF'/F<=2+t q'_(d-2)/q_(d-2)<=4 for d<=6 and 0<t<1. Since D' is nonnegative and dt/ds=1-t^2, delta'<=4(1-t^2)delta/t. The upper constant does not result from an invalid general comparison of logarithmic derivatives of ordered functions.

For the lower bound, the finite switching decomposition of each pair covariance has two crossed source channels. Summation over ordered x,y identifies their masses and produces factor 2. Lift currents on K with sources [xb],[ya] and a not connected to b: only star edge vb may be nonzero, odd in the first current and even in the second. New sources are [xv],[ya], and v is not connected to a. The events for different b are disjoint, because exactly that star edge has odd first-current multiplicity while the others are zero. Summing the new edge weights produces sinh(s)cosh(s). The current partition ratio is cosh(s)^d D(t); the extra physical spin factor 2 has canceled. Squared normalization is required for two currents. Summing oriented a,b counts each unordered pair twice with the already matched covariance normalization, giving
delta' >= 2t(1-t^2)^(d-1) A_2/D^2.
Combining with the upper bound on F and with D<=q_d yields the lower constant
2(1-t^2)^(d-1)/(t q_d q_(d-2)) >= 2(1-t^2)^5/(t q_6 q_4)=L_beta.
This recovers both directions of BE2.

When d<=1 or A_2=0 all responses and derivatives are zero. Unavailable current-source sectors are unnormalized zero sums, not undefined conditioned measures. Only finite current identities are used. Passing the resulting covariance inequalities by free finite-volume limits and nonnegative ell^1 source truncation does not require an infinite-current nonconnection-event limit or uniqueness at 2 beta_c. The more detailed B46 proof was personally fully read earlier, but its vote is not an additional B47 premise or vote.

## 4. Appendix B, BE3–BE6: actual RI insertion and legitimate exploration

In the singleton first-entrance section Q_a, the negative-time path avoids a and the independent future is SRW from a. At fixed level, the number of hit-a atoms is finite; conditional on count and ordered labels the marked paths are independent with the normalized Q_a law. The complementary Poisson process is independent even though it contains infinitely many atoms.

On any outside-v occupation event E with a occupied, select the lowest-label hit-a atom and prepend a,v,a to its future. Its past, label, other atoms and outside-v trace are unchanged; a was already visited. The canonical section remains valid. Deleting exactly those two initial steps is a unique inverse even if the old future already began with the same loop or visited v. On each fixed section of the other variables, SRW Markov factorization gives image measure exactly 1/36 times the original future measure. The pushforward density is instead 36; confusing those directions would be wrong. Integrating the sections, including the independent external Poisson configuration, gives P(E,a occupied,v occupied)>=P(E,a occupied)/36. A finite disjoint partition by the first occupied neighbor proves BE3 for the entire outside-v occupation sigma-field.

The rate-one-per-directed-edge convention rescales discrete Green and capacity, but does not change the jump-chain probabilities 1/6. No preservation of local times or path chronology is asserted. If all neighbors are vacant then v is vacant, so the proof does not assert an unconditional positive insertion bound.

The boundary-first FIFO procedure queries each site at most once. All seeds are completed before nonseed processing; the root raw note makes the enqueued sites explicitly unqueried interior neighbors, consistent with the main's completed-boundary convention. Every occupied RI component in a finite box reaches its inner boundary along a visiting transient trajectory. Thus all occupied sites are eventually queried, and all unqueried terminal sites are vacant. This completeness is a property of the actual RI support, not a generic occupation model.

For a fixed compatible pre-query history, the next v is unqueried and both known sets A,B exclude v. Its event, graph Lambda-A, source w restricted away from v, and tau are measurable using outside-v occupation. A known occupied neighbor is present at each nonseed query. Apply the fixed-site conditional insertion estimate on each such history and sum over the finite decision tree. This proves E F_N/36<=E Theta_N<=E F_N without conditioning on the entire cut or declaring selection independent of its answer. No weight is assigned to an unqueried point; zero-probability histories are used only through zero joint mass.

## 5. BE7–BE10: telescopes, all three costs, and full-real volume choice

For an observed occupied vertex, the exact full variance decrement is delta on the source with that coefficient removed, plus 2w_v sum_{y!=v}w_y G_H(v,y)+w_v^2. Every term is nonnegative. This proves the full telescope and L_beta B_int<=Theta_N<=U_beta B_int on the actual updated graphs. GKS bounds each endpoint term by its full-lattice counterpart; each vertex can be deleted once and has marginal occupation p_u. Hence E Q_N<=p_u sum_v[2w_v(G_Ew)_v-w_v^2]<=2p_u V_w without any occupation independence. A hypothetical delta is at most V_H(w)<=V_Lambda(w), while the actual occupied sum also telescopes; thus both individual tau and total Theta_N are at most U_beta V_Lambda(w).

After all boundary seeds, the graph contains J_(N-1), giving seed FULL loss <=V_w-V_(J_(N-1))(w)<=E_(N-1)(w). This already includes seed endpoints. For the sharp upper bookkeeping write L_N=L_seed+B_int+Q_int and bound Q_int by the all-vertex endpoint estimate; one need not charge seed endpoints again or magnify the seed error by U_beta/L_beta.

Each of the initial and terminal domain variance truncation errors lies in [0,E_N]. Their difference is in [-E_N,E_N], not a one-sided error or a compulsory 2E_N fee. Static retained response equals infinite full loss minus a source-removal term whose expectation is <=2p_u V_w. Combining these facts with the two finite budget comparisons gives exactly BE11. The lower estimate drops nonnegative seeds; the upper uses the seed full-loss bound and the endpoint estimate. BE12 follows from E F_N<=36 E Theta_N<=36 U_beta V_Lambda.

The optional full-E version deletes only O intersect J_N. Its surviving domain contains the final one and has the same restriction inside J_N; the difference in variances is in [0,E_N]. Its partial full loss is therefore <=final full loss, so its left certificate can omit E_N. Its tau then belongs to a locally perturbed infinite graph. The main finite certificate does not silently swap in that version.

For each fixed R, ORM convergence supplies some finite eligible N(R). Fixed-N errors and Gaussian source expressions are continuous on compact R intervals by a common summable Gaussian bound. The least eligible integer above ceil(R^2)+2 is consequently Borel. At fixed N the occupation decision tree is finite, its cylinder probabilities are finite sums of exp[-(alpha/R)cap K], and its thermal weights are continuous in R. This proves the claimed Borel mean; the marked-Poisson occupation thresholds and countable N choice also give joint measurability of f_R. No rate, N-monotonicity, or mesh substitution is used. V_R>=||w_R||_2^2 and p_(alpha/R)<=alpha/(gamma R) give BE14 with C_alpha=1+2alpha/gamma and the stated all-real liminf equivalence.

## 6. BE11: finite exponential integrability and the positive-event equivalence

With B=U_beta V_Lambda(w)>0, the padded predictable a_i=tau_i/B belong to [0,1], and Y=sum X_i a_i<=1. For c=1/36, q=1-exp(-lambda), the conditional factor is
exp(cqa_i)[1-p_i(1-exp(-lambda a_i))]<=1,
using p_i>=c when a_i>0 and 1-exp(-lambda a)>=qa. Finite iteration yields expectation <=1 for the product. Since Y<=1, E exp[cq F_N/B]<=exp(lambda), which proves BE15 and, at lambda=log 2, BE16.

Replacing V_Lambda by V_R weakens the positive exponent. Markov gives the stated exponential tail, and exp(x)>=x^2/2 gives E f^2<=4(72U_beta)^2. Paley–Zygmund at half the mean gives BE18 with denominator 16(72U_beta)^2. Uniform positive mean thus implies a fixed positive event for every sufficiently large real R; the reverse implication is immediate from nonnegativity. This controls rare large proposals but does not prove a positive mean. The complete Gaussian has B>0 in every nonempty box; for a general zero restricted source all proposals vanish, a harmless degenerate case outside the displayed division by B.

## 7. BE12–BE14: single-site upper and Gaussian diffusion at the original critical point

Spin flip makes sigma_v equiprobable and E(U|sigma_v)=sigma_v F_H(v). The two conditional variances agree, and conditioning on + gives K=H-v with nonnegative neighbor fields h. Total variance yields Var_H U=Var_(K,h) U+F_H(v)^2. Along lambda h the derivative of Var U is sum z_x z_y h_a times the third truncated correlation, nonpositive by finite nonnegative-field GHS, including repeated indices. Alternatively DSS Corollary 1.3 gives the same variance domination termwise. Thus delta=F_H(v)^2-[Var_(K,0)U-Var_(K,h)U] lies between 0 and F_H(v)^2. GKS supplies the lower endpoint and F_H(v)<=F_R(v). Free finite limits and ell^1 truncation pass the final inequalities. There is no reverse lower bound: a sole retained spin has unchanged variance and can have F_H(v)>0.

For x outside J_L, the DLR conditional mean of sigma_0 is bounded in absolute value by the original finite-box plus magnetization. Multiplication by the measurable sigma_x gives 0<=G(0,x)<=m_L^+(0). The named original d=3 critical-zero-magnetization theorem implies G(0,x)->0. This uses neither a new clustering theorem nor a rate.

The covariance is positive definite and translation invariant, hence has the standard torus probability measure mu. The normalized box character sum is bounded by 1 and converges pointwise to the indicator of the zero torus point. Dominated convergence identifies its integral limit with mu({0}); the corresponding box average of G tends to zero. Thus mu({0})=0 without assuming a spectral density.

Gaussian Poisson summation gives a nonnegative Fourier transform. Summable-source Fourier interchange then yields F_R(v)=integral of a character times hat w_R and V_R=integral hat w_R^2. Therefore the maximum absolute F_R is F_R(0). Outside a fixed zero neighborhood, the periodized Gaussian is <=C_delta R^3 exp(-c_delta R^2). Inside, Cauchy–Schwarz bounds the normalized integral by sqrt(mu(B_delta)). The denominator obeys V_R>=||w_R||_2^2~pi^(3/2)R^3, by the stated one-dimensional rectangle-sum error <=1/R for all real R. First let R tend to infinity at fixed delta, then delta decrease to zero. This proves h_R->0 and BE24 uniformly in every finite box/history. F_R(0)>=1 ensures h_R>0. Neither eta, nu, amplitudes, nor a substitute short-range covariance is involved.

## 8. BE15–BE17: sampling, complete probabilities, and compensation

The padded martingale differences (X_i-p_i)b_i are orthogonal. With b_i<=U_beta h_R, E M_N^2=E sum p_i(1-p_i)b_i^2<=U_beta h_R E A_N=U_beta h_R E Y_N<=U_beta^2 h_R. This is uniform in N and independent of the possibly huge number of queries. The pathwise c f_N<=A_N<=f_N and Y_N<=f_N give BE26. Positive proposal mass would transfer to actual occupied thermal mass, but is not supplied by the error estimate.

For BE27 normalize increments by U_beta h_R and repeat the finite exponential iteration at lambda=log 2. Its terminal exponent is f_N/(72U_beta h_R)-(log 2)Y_N/(U_beta h_R). On the stated bad event it exceeds (log 2)epsilon/(U_beta h_R); Markov proves the displayed bound. No unknown convergence rate or infinite optional stopping is used.

At each compatible decision node the finite answer sets A,B determine the same ordered history by induction, so the node event is exactly that partial occupation cylinder. Inclusion-exclusion and RI avoidance give rho and pi in BE28. The entire sums are nonnegative probabilities; signed terms cannot be discarded. Summing rho tau or pi tau over nodes gives the actual expectations; the occupied anchor implies pi>=rho/36. This is a finite exact representation, not a computational feasibility or numerical positivity claim.

For common source coefficients z_a=z_v=0, D_av=delta_a(H)+delta_v(H-a), and GKS gives D_av>=delta_v(H). This proves BE29. The path example shows that all mass may be paid by the earlier deletion while the later response vanishes. If the source at a is nonzero, its endpoint removal must be handled separately. No background-response monotonicity is inferred.

## 9. BE18–BE19, raw sources, and status limitations

The conclusions establish the finite-order obstruction, genuine RI boundary exploration, complete error accounting, all-real certificate equivalence, exponential integrability, single-query diffusion, and vanishing sampling error. None produces fixed epsilon,p>0 with P(F_(N(R))>=epsilon V_R)>=p for every sufficiently large real R. BE18 correctly leaves that event and all original field-theoretic goals open.

The source's complete 108-LF root note was freshly read inside the original serialization. Its independently recomputed identity is 10259 B, blob 13edc985123973ef44514683ae125768a7e0ac5d, SHA256 ae52aeb2c95e7d9e83dffc76ee1a2f4eddf3071bcd3d37ecbbd2a412ac65fe1e. I also read each of the four supplementary raw messages completely: supermartingale check, spectral/martingale check, one-sided exponential check, DSS primary suggestion. Each JSON-encoded raw appears exactly once; all original raw identities were rechecked at 03:24:09. No raw body is truncated or replaced by its summary, and no B46 raw is falsely claimed to have been freshly reread through this B47 source.

These materials attribute root's boundary/seed work and checks, and the writer's finite obstruction, exponential, spectral and martingale work to coformation. The source's author-specific primary read claims are not my reads. Statements that the author did not read B44 or a mentioned peer report are personal formation-scope declarations; they do not assert that root lacked separate earlier B44 participation. No B44 proof is used as a premise here; I did not read B44, peers or AGENTS2 for this review.

Main LF5 and LF470 and the freeze's zero-vote/candidate fields retain their actual historical formation status. Current acceptance belongs in a separate record. The new root recovery receipt was read only after my reconstruction: it reports fresh full main and freeze readings, but explicitly only a new source identity fetch plus root's PRIOR complete source reading at 02:39:29/02:39:44. I do not relabel those as root's fresh whole-source read. Root's agreement remains coformation, zero independent votes. This review pre-fills neither root nor author acceptance and does not itself publish or adopt the batch.

## 10. Exact prior personal source scope used in this reconstruction

The recovered main/source/freeze were freshly read as specified above. The following are prior actual personal readings, not inherited source audits and not new full-paper claims:

- B46 main 23082 B/446 LF, blob 4d6f1623094dbc7d6746e35e09b8671b8929ab4c: complete personal reading 02:15:06. B46 entire 53688 B/190-LF source, blob 3a840ec3f38c546e6b5aff632edd0118c92783b6: complete 02:16:07 including its three raws. This detailed finite proof supports the reconstructed appendices; no B46 vote is reused.
- ORM 22312 B/255 LF, blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c, SHA256 a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137: whole read 01:39:45, with bounded LF126–156 read 02:17:04. Its uniform induced-domain error is the named internal interface.
- Sznitman https://arxiv.org/pdf/0704.2560 , arXiv:0704.2560v3: direct ranges L0–797 and L1159–1355, completed 02:12:42, including canonical Q section (1.24)/(1.25), marked PPP (1.42), and weighted Remark 1.4. Not all 45 pages or the omitted construction proof.
- Aizenman–Duminil-Copin–Sidoravicius https://www.unige.ch/~duminil/publi/Ising3d.pdf : direct ranges L0–450 and L464–940, completed 01:39:58; operative original d=3 zero-magnetization statement and finite-current material. Not the complete continuity proof.
- Ding–Song–Sun https://arxiv.org/pdf/2107.09243v3 : my own complete L0–406 read at 02:43:06 during the first B47 review, including finite setup L38–64, Theorem 1.1 L112–114, Corollary 1.3 L123–124, Remark 1.4 L129–136. Not the whole 13-page paper or its full proof; no arbitrary-field ray monotonicity is imported.
- The clear GHS statement preparation was arXiv:1205.6610v5, direct L0–425 at 02:32:15 and union L1790–1949 plus L3181–3220 at 02:32:27; operative finite Theorem 3.6 L1818–1822. The older Lebowitz scan was not a reliably legible full mathematical proof, and screenshot attempts did not yield actual images; no such proof/visual read is claimed.
- Tao's author notes https://terrytao.wordpress.com/2009/04/06/the-fourier-transform/ : bounded actual reading through 02:30:10 of the Z^d/torus, Fourier normalization, Gaussian, Poisson and Bochner interfaces; operative lines 111–115, 234–239, 301, 397–399, 414–420 among the displayed ranges. No original Bochner/Rudin full-paper or book read is claimed.

Finite GKS, DLR/boundary comparison, dominated convergence, finite martingale orthogonality and Paley–Zygmund are named standard interfaces with their operative use explicitly reconstructed above. No new external retrieval was necessary for this replacement review. No capacity theorem, exponent estimate, supercritical result, or numerical calculation fills the missing event.

## 11. New artifact and actual postwrite reading protocol

This is a new UTF-8 review, not a summary-based reproduction of old review bytes. Because local execution remains unavailable it is held in functions.store and created as a content-addressed GitHub blob at the intended own-unit destination. No branch/tree/NAV/peer/Forum mutation is performed by this reviewer. Frozen mathematical/source objects remain unchanged.

After creation I will fetch this exact blob, actually read every line, and record that completed read and identity in one concise separate handoff. The handoff will itself be fetched and actually read, with its completion time reported externally rather than recursively prefilled. Failed/no-output calls are never counted as reads.

**Active mathematical result: one independent reviewer, one recoverable complete B47 scoped PASS, zero mathematical R1. No positive macroscopic certificate or original non-Gaussian conformal scaling limit is established.**
