# Complete independent review of same-SQ native mass and capacity

> 第90批采用的完整非作者审查；所审作者原稿逐字保存在[冻结归档](../../../../../../single-current-mass-and-attachment-intake/frozen-manuscripts.json)。本注记之外逐字保留审稿冻结稿；[来源审计](../../../../../../single-current-mass-and-attachment-source-audit.md)另记冻结文件逻辑别名，未改动原审稿 metadata。

2026-10-08 UTC. Ising 3.3.3. Reviewer: current_six_degree_continuation. Reviewed author: review_native_initial_cost.

**Verdict: PASS, with no mandatory mathematical or scope correction.** This review reconstructs the entire frozen SMC manuscript, SMC1–SMC23 and every unnumbered proof and limit passage. The accepted result is a fixed-positive-probability localized mass and actual-covariance capacity event for the original single-current odd component on the existing SQ list, with its displayed potentially vanishing capacity threshold. Its combination with IB gives a vanishing Binder lower bound. Neither a positive limiting native-information floor nor the original non-Gaussian conformal-limit problem is resolved.

## 1. Exact object, independence and source boundary

The sole new mathematical review object is single-current-spatial-mass/same-sq-native-mass-and-capacity.md: 22,568 UTF-8 bytes / 313 literal LF, SHA-256 569a9a7e91a4e73d85775b14fb91efe11a6a14753f1a21d3f0f2e6d9a8a7ce32, Git blob 687ef2f2c9dc304af36eac435b1de459c9b93a2f. Author freeze is 2026-10-08 19:40:53 UTC; the reported complete four-object readback is 19:44:19 UTC. I separately fetched and independently recomputed the identities of that object and the complete 789-LF ledger, 115-LF protocol and 126-LF freeze. All 1,343 author LF were read. The exact companion identities are recorded in this review's ledger.

I received no SMC draft or new derivation before its freeze and supplied no SMC proof step or repair. NI is the SMC author. Root provided the task and scope navigation and separately read for adoption; root's reading is not an additional independent vote. My own older ID, IHR, CT, VPR, MNP, RHC and CIC authorship, and my earlier reviews of other unit-3.3.3 manuscripts, are disclosed. In particular I recheck CT and ID below as premises I previously authored, not as new independent reviews of those ancestors. NI's earlier independent PT review is likewise not a second PT vote or a substitute for reconstructing PT's input here.

Nineteen mathematical repository objects were freshly read in full in this review, totaling 4,108 LF: ND327/NDR114; IB239/IBR140; NC325/NCR146; NLM121; RC251/RCR168; CT243/CTR296; PT-published241/PT-review218; FE215/FER139; ID260/IDR146; SQ245/SQR274. PC was read at LF 1–25 and 281–472; PCR at LF 71–143, totaling a further 290 LF. Those two are explicitly partial reads. Each read object was independently fetched and byte-identified. Twenty objects with named immutable repository paths were additionally fetched by those exact paths and their full returned strings matched the blob strings. PT's raw body was also fetched: deleting exactly canonical LF 3–4 yields that entire raw 239-LF object byte for byte, so it is not counted as another fresh mathematical read.

The author-listed NL, NOM and NRS were not freshly fetched or read for this review and are not needed as separate premises. Their identities remain explicitly attributed to the author ledger, not promoted to reviewer-verified objects. Reading the complete cited reviews does not inherit their reviewers' whole-primary-paper or ancestor-reading claims. In particular the inherited critical uniqueness, current finiteness and Hardy-bubble inputs retain their adopted source-chain scope.

I freshly opened official ADC arXiv:1912.07973v4 and read the actual MMS statement and comparison at renderer LF 651–679, and Theorem 5.6, its displayed proof and the pointwise consequence at LF 825–879. This is a bounded primary read, not the entire paper or a new audit of the transfer-matrix ancestry. The accepted sliding theorem is (5.24), valid for nearest-neighbor ferromagnets in dimension greater than two at beta at most beta_c. The displayed intermediate (5.35) has the scaling issue already flagged in the author/source history; no new correction of that primary is claimed here. The proof below uses the published theorem with its stated scope. The primary retrieval identities and actual read ranges are recorded without publishing a mirror of the paper.

## 2. SMC1–SMC3: original law and capacity

At each fixed real R the full Gaussian w is strictly positive and summable. Thus W, lambda and V are finite, with lambda>0 and V>=sum_i w_i^2>0. The finite original endpoint density is w_a w_b G_H(a,b)/V_H. Multiplication by the sourced-current probability cancels its source partition normalizer and yields
\[
 \frac{w_aw_b\,\mathsf w_H(n_1)}
 {V_H Z_H}\,\mathbf1_{\{\partial n_1=a\triangle b\}},
\]
followed by one independent vacuum current with denominator Z_H. Here Z_H is the normalized spin partition, equal to the vacuum-current partition; isolated spins contribute one. There is no deleted-domain source variance or surviving-variance tilt in this experiment.

The parity boundary forces distinct a,b into the same first-current odd component. For a=b the parity boundary is empty but a remains a marked root; an isolated root is a singleton. In every case the root odd set S lies in the first-current positive set T, which lies in the pair-plus-vacuum positive set C. Integrating out the auxiliary vacuum leaves exactly the original one-current marginal for (S,T). No lower event for C can be pulled back through this inclusion without another argument.

For a deterministic finite nonempty A and a nonzero nonnegative trial b supported there, the denominator b^TG b is strictly positive already from nonnegative entries and G_ii=1. With a fresh original spin sample,
\[
 b\cdot F=E[X_w X_b]=E[E(X_w\mid\sigma_A)X_b].
\]
Cauchy–Schwarz gives the trial quotient at most the normalized complete prediction energy, hence SMC3 and the upper bound one. The change of variables p_i=b_iF_i/(b\cdot F) gives exactly inverse probability-measure energy for K_R(i,j)=VG_ij/(F_iF_j). Conversely any such p is realized by b_i proportional to p_i/F_i. Empty A has capacity zero. This concerns only the stated nonnegative coefficient class, not equality with unrestricted signed regression. For a sampled finite A the same deterministic Hilbert inequality is applied after fixing A; the current record does not condition the fresh spin law.

## 3. Same SQ and the deterministic inputs SMC6–SMC10

I checked the record/quasirecord choice in the complete SQ proof. The logarithmic actual-bubble input gives a positive limsup of (n+1)^{3/2}G(ne_1). An unbounded amplitude permits records; a bounded amplitude permits arbitrarily late points above a fixed eta with one finite past-envelope constant. Neither case gives a new selector preserving an arbitrary external bad-scale list. SMC retains exactly that original list, with R=floor(n/16), after discarding a fixed beginning.

Gaussian summation gives W comparable to R^3. Positive definiteness of G and nonnegative Gaussian Fourier transform give F_i<=F_0=lambda. Reflection symmetry in the convolution gives the separate exact lower bound
\[
 F_i=w_i\sum_zG(z)w_z\cosh(i\cdot z/R^2)\ge\lambda w_i.
\]
Therefore lambda sum w_i^2<=V<=lambda W, so V is comparable to lambda R^3. These are infinite-state identities; SMC does not impose them on a finite free boundary before taking its fixed-R limit.

MMS and the selected history yield, for |z|_infinity<=4R,
\[
 G(z)\le C a_R(1+|z|_\infty)^{-3/2},
 \qquad a_R=\lambda/R^{3/2}.
\]
Indeed lambda>=cR^3G(ne_1) from the lower MMS bound on B_R, and n+1 is comparable to R. The entire radius 4R is below n. The selected positive amplitude gives a_R>=c; pointwise infrared summation against the Gaussian gives lambda<=CR^2 and a_R<=C sqrt R. The diagonal belongs to these estimates.

For distances beyond that history SMC uses the distinct all-real CT3 input. MMS gives G(z)<=C chi_r/r^3. With m=floor R>=R/2, chi_m<=C lambda, and the sliding theorem gives chi_r/r^2<=C chi_m/m^2 for r>=R. This proves G(z)<=C lambda/[R^2(1+r)] at fixed model coupling. No near-field SQ bound is extended to arbitrary radii or to punctured domains.

The CT containment estimate is for the original complete C with the complete Gaussian source, not an arbitrary vanishing-variance envelope. Its proof truncates source mass without renormalizing, applies six finite-free reflected screens and the far-field bound, and restores the Gaussian tail. Consequently Q_R(C not subset B_LR)<=C/L is usable here for all fixed L>=4. Its only use for S,T is the valid upper escape bound.

The one-visit identity and two-visit inequality apply to C. Their source-normalized finite formulas, with all labels retained, give after smearing
\[
 Q_R(i\in C)=F_i^2/V,\qquad
 Q_R(i,j\in C)\le2F_iF_jG_{ij}/V.
\]
For i=j the first formula is exact; the second is a valid factor-two upper bound. Repeated source marks retain a root. CT14 independently retains these identities via the actual complete-record law. Inclusion permits only their upper use for S or T.

## 4. SMC12–SMC13: reconstructing ND with every partition factor

Fix a finite free graph H with finite nonnegative couplings K_e and a nonzero nonnegative source. Source sectors with G_H(a,b)=0 have zero raw weight and need no normalized sourced law. The original V_H is positive. Write t_e=tanh K_e and
\[
 Z_{\rm cur}(U)=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh K_e.
\]
This follows by summing even and odd integer counts edge by edge, with zero-coupling edges interpreted directly.

Condition only on the complete odd-root record r=(a,b,S,xi) of the first current. All first-current crossing parities from S are even. Its internal odd component already carries both source marks, so the outside parity is empty. Conditional parity factorization gives a vacuum current on D=H minus S and independent even crossing counts, whose zero probabilities are sech K_e. The independent second current remains a vacuum on the whole H. This is different from positive-T conditioning, which forces crossing counts to be zero rather than merely even.

If a deterministic query A avoids S, expose the union K of all pair-support components meeting A on the avoidance event. K lies in D, contains A and has two vacuum colors internally, every internal component meeting A. Let W_A(K) be that raw internal weight, including singleton queried vertices. The two outside vacuum sums contribute respectively Z_cur(D\setminus K)/Z_cur(D) and Z_cur(H\setminus K)/Z_cur(H). First-color K-to-S edges additionally must have their even counts zero. Thus the exact avoidance probability is
\[
 \sum_{A\subseteq K\subseteq D}
 W_A(K)\,r_D(K)r_H(K)
 \prod_{e:K\leftrightarrow S}\operatorname{sech}K_e.
\]
First-color K-to-(D\setminus K) and all second-color K-crossings are already zero in the component decomposition; none receives an extra factor. First-color crossings elsewhere, outside K, are unrestricted even counts and normalize to one.

For two full-H vacuum currents, the probability that S is not connected to A is the same internal sum with r_H(K)^2. To compare terms, adjoin the vertices of S successively. The even-partition insertion ratio has the expansion
\[
 \frac{Z_{\rm ev}(U\cup\{v\})}{Z_{\rm ev}(U)}
 =\sum_{\substack{L\subset E(v,U)\\ |L|\ {\rm even}}}
 t^L\langle\sigma_{\partial_U L}\rangle_U.
\]
All coefficients are nonnegative. Domain GKS increases existing correlations under enlargement and adds nonnegative new terms. Applying this to U=D\setminus K and D, then adding S in the same order, proves
\[
 \frac{Z_{\rm ev}(D\setminus K)}{Z_{\rm ev}(D)}
 \ge\frac{Z_{\rm ev}(H\setminus K)}{Z_{\rm ev}(H)}.
\]
The cosh ratio in r_D(K) covers exactly the D-edges incident to K. Multiplication by the displayed K-to-S sech product adds precisely the missing H-edges incident to K, once each. Hence this product times r_D(K) is at least r_H(K). Termwise comparison increases avoidance and therefore decreases hitting, which is exactly SMC13.

If A meets S, both hit probabilities are one with the retained length-zero connection. Empty A gives zero. Coincident sources and isolated roots obey the same formulas. This argument proves the specified hitting comparison; it does not give stochastic domination for arbitrary increasing current events. The finite conditional estimate belongs to ND and is properly credited.

## 5. SMC14: the conditional quantile, not a lower inclusion transfer

Let I be a finite observer, Z=|C intersect I|, m=EZ, r_2=EZ^2 and b_I(v)=sum_{u in I}G_H(u,v)^2. Double-vacuum switching gives P(u connected to v)=G_H(u,v)^2, including u=v. Apply SMC13 to one query at a time and union-bound the possible connections to S. It follows on the actual odd-record sigma-field that
\[
 E[Z\mid r]\le Y:=\sum_{v\in S}b_I(v).
\]
For 0<=z<m, the event {Y<=z} is record-measurable. Consequently
\[
 m=E[Z1_{\{Y\le z\}}]+E[Z1_{\{Y>z\}}]
 \le z+\sqrt{r_2P(Y>z)}.
\]
Take z=m/2. Since Y<=B_I^*|S|, the event Y>m/2 implies |S|>m/(2B_I^*), giving m^2/(4r_2) as claimed. On m>0, r_2 and B_I^* are positive; the zero-mean case is vacuous and requires no division. The original endpoint sampling has never changed.

This is why the positive augmented mean is useful: it is bounded conditionally by the bubble potential of the already realized native S. SMC does not reason that a lower quantile of C survives in its smaller subset. The direction and original conditional law are both essential.

## 6. SMC15–SMC18: the full-domain observer budget and mass event

Put I=B_R. Squaring the two valid local envelopes, multiplying by the three-dimensional shell count and keeping the origin yields
\[
 \sum_{|z|_\infty\le4R}G(z)^2
 \le C\left[1+\sum_{r=1}^{4R}\min\{1,a_R^2/r\}\right]
 \le C a_R^2 D_R.
\]
For a_R^2 between one and 4R split at its ceiling. The lower part costs O(a_R^2), and the upper harmonic part costs O(a_R^2 log_+(R/a_R^2)). If the cutoff exceeds 4R the entire sum costs O(a_R^2). If a_R^2<1, its fixed positive lower bound pays the origin and the harmless first terms. Fixed multiplicative envelope constants are absorbed by changing the split and adding a fixed harmonic constant. Thus no diagonal is silently dropped.

For |v|<=3R, every observer displacement is within 4R. For |v|>3R, every |u-v| is at least 2|v|/3 and at least R, so CT3 gives
\[
 \sum_{u\in B_R}G(u-v)^2
 \le C R^3\frac{\lambda^2}{R^4|v|^2}
 \le C\lambda^2/R^3.
\]
Combining proves the supremum over the entire lattice, not just B_R or B_LR. Monotonicity G_H<=G makes the same bound valid for the finite-domain supremum required by ND. No infinite global bubble is being used.

The exact augmented mean obeys
\[
 m_R=\sum_{i\in B_R}F_i^2/V\ge c\lambda,
\]
because w is bounded below on B_R, |B_R| is comparable to R^3 and V<=C lambda R^3. The upper two-visit formula gives
\[
 r_{2,R}\le 2\lambda^2 V^{-1}\sum_{i,j\in B_R}G(i-j)
 \le C\lambda^2.
\]
Indeed w_z>=e^{-6} on B_2R, so sum_{B_2R}G<=e^6 lambda without any new scale assumption. Each row of the double sum is bounded by that quantity.

These bounds in SMC14 force |S|>c_0 R^3/(lambda D_R) with probability at least eta_0>0. The precise infinite passage is checked in Section 9 below. Crucially eta_0 uses the observer B_R and does not depend on the later containment radius L.

Choose one fixed L so that C/L<=eta_0/4. Since T subset C, intersecting with whole-T containment loses at most eta_0/4 and retains at least 3eta_0/4. The fixed L is chosen after eta_0, not by an implicit equation involving a volume-dependent mass probability.

## 7. SMC19–SMC21: legitimate trial, exact cancellation, same event

Let A=S intersect B_LR. Its unnormalized counting measure gives the trial probability 1_A/|A| when A is nonempty. Therefore
\[
 \operatorname{Cap}_R^F(A)\ge
 \frac{|A|^2}{\mathcal E_R(A)},\qquad
 \mathcal E_R(A)=\sum_{i,j\in A}\frac{VG_{ij}}{F_iF_j}.
\]
Equivalently, the Rayleigh trial is b_i=1_A(i)/F_i. It is an allowed nonnegative vector chosen after the set is known; no random choice of the source law or endpoint density occurs. The proof does not need F_i comparable to lambda throughout the large box. This avoids an unnecessary L-dependent lower-potential replacement.

By the permitted upper inclusion and the actual two-visit estimate, each term satisfies
\[
 P(i,j\in S)\frac{VG_{ij}}{F_iF_j}\le2G_{ij}^2.
\]
All factors of V and F cancel exactly, including coincident queries. Thus the mean energy is at most twice the unweighted bubble double sum on B_LR.

For each row, distances up to 4R cost C lambda^2 R^{-3}D_R by the local shell bound. At distances from 4R to 2LR the far-field square gives shell cost C lambda^2/R^4, summed over O(LR) radii. This adds at most C_L lambda^2/R^3. Multiplying by |B_LR|<=C_LR^3 gives
\[
 E\mathcal E_R(S\cap B_{LR})\le C_L\lambda^2D_R.
\]
Only L is now in the constant; the local SQ envelope has not been extended to 2LR.

Choose K>=4C_L/eta_0. Markov then spends at most eta_0/4 on failure of energy<=K lambda^2D_R. Intersect with the previous mass/containment event. The resulting event has probability at least eta_0/2. There A=S because T is contained and S subset T. On this very same event,
\[
 \operatorname{Cap}_R^F(S)\ge
 \frac{c_0^2 R^6}{K\lambda^4D_R^3}.
\]
Reducing c and p proves SMC4 with constants independent of R. Neither intersection uses independence. The two powers of D_R from squared mass and the one from energy explain the exponent three; this is a bound for the chosen trial, not an optimal-capacity upper bound or proof that the logarithm is necessary.

## 8. SMC11, SMC22–SMC23 and the optimized vanishing rate

I separately read and reconstructed the full new PT input and its complete review. PT conditions on the complete positive first-current T, so the remaining first current is vacuum on H minus T with zero crossings. For an independent second sourced current the joining probability conditional on T is rho_T. The independent sourced-plus-vacuum hit probability is h_T. On the positive surviving-source branch the exact avoidance sums give
\[
 1-\rho_T=s_T E a_T,\qquad
 1-h_T=s_T E a_T^2,\qquad 0<s_T\le1,
\]
with a_T a positive partition ratio and the expectation under the genuine surviving-domain pair law. No false pointwise upper bound on a_T is required. Cauchy–Schwarz yields h_T<=2rho_T-rho_T^2. If the surviving source variance is zero, the source vanishes on the complement and both probabilities equal one, so no quotient is defined there.

The physical fourth switching identity, with all repetitions retained, gives E rho_T=delta for the original first-source experiment. Jensen then gives E h_T<=2delta-delta^2. The deterministic hit/prediction identity has a nonnegative entrywise partition-ratio variance remainder; smearing against nonnegative target weights proves prediction<=hit. This is enough for PT's exact same-source SMC11. It is not a claim that the remainder is a positive-semidefinite matrix for arbitrary signed targets.

Together with capacity monotonicity, SMC3 and the positive event just proved yield
\[
 2\delta\ge E\operatorname{Cap}_R^F(T)
 \ge E\operatorname{Cap}_R^F(S)
 \ge c/(a_R^4D_R^3).
\]
All spin prediction quantities use a fresh original spin state and are averaged over the original current record.

IB already proves the other certificate with this same full Gaussian source and same SQ list. Its native odd path has radial first-visit vertices with mutual distances at least their label gaps and all positions in the fixed core. The combined infrared/SQ path sum is bounded by C[1+log(1+a_R)]. Its fixed positive source-separation probability and native-capacity comparison give SMC23, delta>=c a_R/[sqrt R(1+log(1+a_R))]. The path is in the original sourced current; IB's separate larger-C bubble argument is not substituted for this statement.

Since c<=a_R<=C sqrt R, both D_R and 1+log(1+a_R) are at most C ell_R, where ell_R=log(2+R). Hence two genuine lower bounds are
\[
 f_R=c_1a_R/(\sqrt R\,\ell_R),\qquad
 g_R=c_2/(a_R^4\ell_R^3).
\]
For positive numbers max(f_R,g_R)>=f_R^{4/5}g_R^{1/5}. The a_R powers cancel, leaving c R^{-2/5}ell_R^{-7/5}. This checks both the order of the weights and both logarithmic losses. No fictitious choice of the actual model amplitude is made.

If a_R stays bounded, the new capacity/Binder certificate is at least c ell_R^{-3}. That still vanishes. In the allowed upper-amplitude regime it can be much smaller. The combined bound is also vanishing and cannot contradict delta_R tending to zero. SMC does not claim a scale-uniform positive prediction, intersection, or capacity floor.

## 9. Fixed-R finite-to-infinite and full Gaussian order

The finite ND statement is used with the Gaussian restricted unchanged to the growing outer graph H and its true finite F_H,V_H. Fix R and I=B_R first. Summability and finite-spin convergence give V_H->V>0 and F_H(i)->F_i for each of the finitely many i in I. Therefore m_H>=c lambda eventually. The outer threshold may depend on R, which is permitted.

On that tail, F_H<=F<=lambda, V_H>=V/2 and G_H<=G give r_{2,H}<=C lambda^2. The observer supremum over all v in H is uniformly bounded by the full-lattice estimate already proved. Thus the finite event |S|>c_0 R^3/(lambda D_R) has a common positive probability for all sufficiently large H, with constants independent of the chosen SQ scale.

FE fixes source pairs and paths before exhaustion. Its parity change of measure has a path-dependent finite density bound; the reflected vacuum screen then gives finite complete two-current components and full integer-record TV. This does not supply a useful uniform bound for moving sources by itself. The record includes both internal integer colors and zero crossing counts. Extracting the first-color positive set and its odd-root set is a deterministic map, including equal marks, so it preserves TV.

ID's summable marked extension applies because sum_{a,b}w_aw_b=W^2 is finite at every fixed R and every correlation is between zero and one. On a fixed finite pair list FE gives the complete-record limits and convergent source normalizers. The remaining unnormalized tuple mass is uniformly bounded by its coefficient tail, and the original V_H tends to V>0. This establishes the genuine full-source marked-record TV with no reweighting by a mass, capacity or response. It is not TV of entire infinite current configurations.

The native mass event is a bounded measurable function of that countable complete record, however far the component reaches. Its probability therefore passes directly; calling it a cylinder is unnecessary. Quantitative CT containment is applied afterwards in the already established infinite law.

The energy mean does not need a scale-uniform integrability passage. At fixed R,L, it is a finite sum over B_LR squared with deterministic finite coefficients V G_ij/(F_iF_j). The actual infinite two-visit inequality bounds it directly. The capacity is evaluated on finite sets, not by taking a limit of an infinite covariance inverse.

PT's corresponding full-source limit also respects this order: two independent completed pair records pass its hit event, while the fourth-defect joining uses its separately appropriate two-sourced record. Finite deterministic observed sets have positive spin-marginal denominators; finite-family truncation and the energy bound V pass the predictor mean. Absolute summable target tails are controlled in L^2 uniformly over observed sets. No finiteness theorem for an arbitrary union of four independent currents is needed. Finally and only then may R vary along the one specified SQ list.

## 10. Deduplication and complete disposition

ND already proves the finite conditional-decoration comparison and its conditional-moment quantile. Its earlier critical specialization, and NLM's localized mass corollary, assume a two-sided power regime and a compact source; at the endpoint they retain logarithmic losses. NC's native variance/capacity criteria require a native occupation input and do not obtain it by a reverse inclusion from C. RC's positive mass and actual-kernel energy are for C. IB's radial native certificate is already established and is retained verbatim in mathematical strength. PC's earlier same-SQ capacity progress is used only in the read native-path/source portions. None of those distinctions can be removed merely because the notation resembles SMC.

The present verified combination is the full-Gaussian, same-SQ evaluation of ND with a finite observer but an entire-domain supremum, followed by whole-T containment and a counting-measure native capacity trial on the same probability event. Its optimized rate is a consequence of that new bound and the old IB bound. This is a bounded-source comparison, not a repository-wide or literature-wide priority claim.

| Author range | Independent check | Disposition |
|---|---|---|
| SMC1–SMC3 | Original ordered source law, repeated root, nonnegative covariance capacity and fresh spin experiment | Pass |
| SMC4–SMC5 | Same-SQ quantifiers, fixed positive event, potentially vanishing thresholds | Pass in precisely stated scope |
| SMC6–SMC10 | Full Gaussian normalization, local versus far envelope, original C visits and escape | Pass with adopted exact-source scope |
| SMC11 | Positive-T conditional partition proof, zero branch, original fourth defect and predictor bound | Pass |
| SMC12–SMC13 | Odd-record exterior, two actual domains, cosh compensation and avoidance direction | Pass; credited ND |
| SMC14 | Record-conditional mean, Cauchy–Schwarz and native quantile | Pass, including zero case |
| SMC15–SMC18 | Mixed shell bound, all-space observer supremum, actual moments and native event | Pass on existing SQ |
| SMC19–SMC21 | Correct Rayleigh trial, exact F/V cancellation, fixed-L far shells and three-event intersection | Pass |
| SMC22–SMC23 and optimization | PT comparison, credited IB path estimate and weights 1/5,4/5 | Pass; no positive limiting floor |
| Section 7 and remaining prose | Fixed R first, unchanged summable marks, complete integer records, then SQ scale | Pass |

**Mandatory changes: none.** No simulation, current-count cutoff, numerical graph search, author helper execution or filesystem operation was used. Only the reviewer's previously frozen UTF-8 identity routine was used for provenance. The author four objects, all source objects and every prior freeze remain unchanged. This is one complete independent review of SMC and no additional independent vote for its premises.
