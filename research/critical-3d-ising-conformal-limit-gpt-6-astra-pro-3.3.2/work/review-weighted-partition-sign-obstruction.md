# Complete non-author review of the negative weighted partition integrand

Review date: 2026-10-08. Unit: Ising 3.3.2. Reviewer: occupied_proof_review.

## 1. Verdict and scope

PASS for both complete frozen author and final canonical manuscripts, PO1--PO12 and the entire finite-graph construction. No mathematical correction is required. The entire source-weighted integrand in SM15 is strictly negative for the stated partition, including all three diagonal terms and all six ordered distinct-component terms. A particular ordered pair of sourceless currents realizing that partition has strictly positive probability under the original finite Ising double-vacuum law.

This proves a pointwise obstruction. It does not compute or prove a negative sign for the average B_f, the average signed remainder R_f, or a critical-lattice quantity. I independently reconstructed the analytic calculation, read the entire exact driver and output, replayed both routes, and separately checked the unsymmetrized clearing expression on the same eight exact variance values.

The author is frontier_intake. I did not contribute to the PO construction or derivation. I previously independently reviewed SM and SB, and was an author of the earlier CPB and NC work; those roles do not make me an author of this new example. The later abstract three-state clock discussion was neither read nor used in this review. The frozen SM and SB manuscripts and their reviews remain unchanged.

The task was carried out through read-only GitHub access and pure V8 evaluation while the shell was unavailable. No repository, remote ref, Forum entry or source object was modified in preparing this review. The text is supplied for subsequent persistence and publication by the coordinating investigator.

## 2. Frozen author, driver and output bindings

| Object | Exact identity | Reading and verification |
|---|---|---|
| PO author text, A negative fully weighted double-vacuum partition integrand | 10,308 UTF-8 bytes / 150 LF; SHA256 b1ee2b9aab27fa4d5b5aa413bcfddca15625d8216548315b8482c9c7e6216609; Git blob 1de5689ae20d407d49a2f45d86d90949a40176bc | Fresh full read; every PO1--PO12 formula and the complete accompanying scope statements independently reconstructed. |
| Exact two-route driver | 3,909 bytes / 86 LF; SHA256 7336fc17942e37d382a396e294cb711f5a40782b7081ed7ae4bb97fb8a87823e; Git blob e6b19b9c72faca8ea9f74aef62736515d37a6909 | Fresh complete read, arithmetic and graph/domain indexing audit, exact replay in pure V8. |
| Frozen rational output | 1,860 bytes / 142 LF; SHA256 400fc4ec045778468caa42fb5a23d29e178e30e10ec33fa7fd13af399fe34a48; Git blob 8430e39b58df8b8eff467235635c5f42ec416e43 | Fresh complete read; serialization of my replay equals every byte of this output. |

The source interface is SM14--SM15. The author identifies the frozen raw SM object as 21,921 bytes / 349 LF, SHA256 68b0abd5171b2b93cff1716ab5fb86073945fb28fed49c66e36ec7ff822890dc, blob c0d74f151747b5511f256964ec95583c36146643. I previously read and independently reconstructed that complete raw object and its exact final canonical, blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, in the immediately preceding SM review. Their mathematical displays, including SM14--SM15, are identical. I additionally reconstructed the entire common-partition algebra printed directly in PO1--PO4; the validity of this review does not rely on an unexamined sign assertion in SM.

After the coordinating publication, I directly fetched own work/collision-mass-signed-remainder.md at commit 511bb633b9fea4a6377ec56cbca23174b99c7188. Its returned blob is c979d46cbec1fa60fd524d72a55d55d31984e2a8, with 22,621 bytes / 349 LF and SHA256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. The complete returned text equals the previously read canonical byte for byte. This binds the adopted source to an actual published commit; it does not claim that I audited the entire publication tree.

The reused rational class originates in the SM driver, 6,209 bytes / 93 LF, SHA256 2212dbc7d4457275379903e52a60d8607aed517d365ff1919615ffa70be89fbb, blob 14c4eb489c99f4f248e95da52340fb412cf55507. That entire driver and its class were read and replayed in the previous review. Here I rechecked the class as actually included in the new 86-line driver. Reuse of exact arithmetic is not reuse of a previous graph calculation.

These byte identities bind exact text and executable objects. They are not mathematical proof by themselves, nor a claim that the objects had already been attached to a published branch at the time they were read.

## 3. The random quantity is the full original-law integrand

In each deterministic induced graph A, the spin law is the free zero-field law with inherited couplings and the original coefficients restricted to A. Its centered source mean is zero, so V_A is indeed the variance, as well as the displayed second moment. No source coefficients are retuned after deletion.

Let Pi be the complete vertex partition under two independent sourceless currents, including all isolated vertices. If C_w=T has been completely exposed, the unrevealed currents on H minus T are fresh double-vacuum currents on that induced graph. For a different original component S, the corresponding variance loss in the remainder is
\[
 V_{H\setminus T}-V_{H\setminus(S\cup T)}
 =L_S-J_{ST}.
\]
The part containing a deleted root contributes zero to the remainder sum.

Writing W=sum_x f_x=sum_{T in Pi}m_T, the first term of B_f is therefore the expectation of
\[
 W\sum_{S\in\Pi}m_SL_S^2
 =\sum_{S,T\in\Pi}m_Sm_TL_S^2.
\]
The second is the expectation of
\[
 \sum_{S\ne T}^{\rm ordered}m_Sm_T(L_S-J_{ST})^2.
\]
This is one common original vacuum partition, not two unrelated partition draws. Conditional remainder sampling is used exactly where the clearing identity requires it.

Subtracting leaves the diagonal squares and ordered terms m_Sm_T(2L_SJ_ST-J_ST^2). For every fixed partition, the weights and J_ST are symmetric in S and T. Pairing the two orders turns their full ordered sum into
\[
 \sum_{S\ne T}^{\rm ordered}
 m_Sm_T J_{ST}(L_S+L_T-J_{ST})
 =\sum_{S\ne T}^{\rm ordered}m_Sm_TJ_{ST}L_{S\cup T}.
\]
There is no extra factor two and no probabilistic inequality at this symmetrization step. This proves exactly B_f=E I_f(Pi), with the I_f in PO3. It also identifies why a negative value of this entire integrand is stronger than a negative single pair contribution.

## 4. The graph and partition are admissible

The graph has ten distinct vertices and eleven edges: five in the core and six pendant leaf edges. It is finite, free, zero field and ferromagnetic. The three tangent values 1/10, 99/100 and 1/10000 lie strictly between zero and one, so every physical coupling J=atanh(tangent) is strictly positive and finite. In particular the calculation does not set a coupling to infinity or set a displayed edge to zero.

The partition has exactly three blocks:
U={a,b}, S={z,z1,z2,z3}, T={w,w1,w2,w3}.
They cover every vertex without overlap. The prescribed source masses are 2,3,3: the two gates have zero coefficient, while a,b and all six leaves have coefficient one.

For the exhibited record, current one is two on precisely seven edges, namely ab and the six leaf edges, and zero on all four gate-to-core edges. Current two is zero everywhere. Each vertex has even incident total current: two at a,b and each leaf, and six at either gate. Thus both current boundaries are empty. The occupied union connects exactly U, S and T separately and has no fourth component.

In the normalized vacuum-current convention, the first current has weight J_ab^2 times the six leaf-coupling squares divided by (2!)^7. The second current has weight one. Independent normalization gives precisely PO7, with denominator 2^7 times the square of the sourceless partition sum. That partition sum is finite and strictly positive on this finite graph. The record hence has strictly positive probability, and so does the event of its vertex partition. This proof concerns the actual integer-current law; it is not an arbitrary covariance matrix or a putative partition distribution.

The source weights are observable coefficients, not external magnetic fields. They do not change the sourceless-current probability of this record. This point also validates the later perturbation of the two gate coefficients.

## 5. Independent reconstruction of all analytic variances

Summing a leaf spin gives 2 cosh(J_epsilon), independent of its parent spin. Thus integrating any complete retained leaf star leaves the zero-field core law unchanged. Conditional on a gate spin, the three leaf spins are independent with mean epsilon times that spin. Their sum has mean 3epsilon times the gate and conditional variance 3(1-epsilon^2). This step retains all diagonal leaf variances.

A length-two path with tangent t on both edges has effective endpoint tangent t^2. Combining one such path with the direct edge gives
\[
 g_1=(d+t^2)/(1+dt^2).
\]
Combining both paths with that edge gives
\[
 g_2=(d+2t^2+dt^4)/(1+2dt^2+t^4).
\]
These are the exact a,b correlations, not large-coupling approximations.

Conditional on a and b, either surviving gate has mean c(sigma_a+sigma_b), with c=t/(1+t^2), because tanh(2 atanh t)=2t/(1+t^2). Thus p_1=c(1+g_1) and p_2=c(1+g_2) are its correlations with either endpoint. In the two-gate core the gates are independent conditional on a,b, so their mutual correlation is k_2=2c^2(1+g_2). This confirms every definition in PO8.

In the full graph, the conditional source mean after integrating leaves is sigma_a+sigma_b+3epsilon sigma_z+3epsilon sigma_w. Its square has endpoint term 2+2g_2, endpoint-gate cross term 24epsilon p_2, gate diagonal term 18epsilon^2 and gate cross term 18epsilon^2 k_2. Adding the conditional variance 6(1-epsilon^2) gives the first line of PO9.

After deleting one whole star, the analogous source is sigma_a+sigma_b+3epsilon times the remaining gate. Its variance is 5+2g_1+12epsilon p_1+6epsilon^2. Deleting U leaves two independent three-leaf stars; each has source variance 3+6epsilon^2, so their sum is 6+12epsilon^2. Keeping only one star gives 3+6epsilon^2. Deleting both stars leaves the single edge ab with variance 2+2d. Deleting all three blocks leaves the empty graph and variance zero.

This accounts for all eight domains: full H; minus U; minus S; minus U and S; minus T; minus U and T; minus S and T; and the empty graph. The two symmetric pairs are equal for a structural reason, but both are separately present in the direct enumeration. No domain has been replaced by a spin conditional distribution with fixed exterior spins.

At the exact parameters, substitution gives every fraction in PO10. In particular the small positive leaf coupling has not been rounded away in any term.

## 6. The full weighted sign and the finite-parameter distinction

With masses (2,3,3), the diagonal part is 4L_U^2+18L_S^2. The U,S and U,T pairs each have two orders and each individual mass product is six; their equal combined contribution is 24J_US L_US. The S,T pair has two orders with mass product nine, giving 18J_ST L_ST. These are all terms of PO3.

The exact result is
\[
 I_f(\{U,S,T\})=
 -\frac{5840928674728018100839214577637723254401119}
 {700919679547631585851078501250000000000000}<0.
\]
The denominator is positive and the numerator is strictly negative. The diagonal squares and the other pair terms have already been included; the sign is not obtained by selecting only J_ST.

I also independently regrouped the same exact eight variance values using the unsymmetrized PO4 expression,
\[
 W\sum_Sm_SL_S^2
 -\sum_{S\ne T}^{\rm ordered}
 m_Sm_T\big(V_{H\setminus T}-V_{H\setminus(S\cup T)}\big)^2,
 \qquad W=8.
\]
This produced exactly the same rational fraction. That extra check specifically tests the ordered-pair and source-mass factors. It does not sample the vacuum law or compute its expectation.

The limiting explanation in PO12 is correct: with d=1/10 fixed, epsilon approaching zero and t approaching one, the losses tend to 4,3,7,39/5 and the mixed differences to zero and -9/5. The full integrand tends to 64+162-6318/25=-668/25. Neither endpoint parameter is admissible for the positive-probability finite-current proof, and the manuscript does not use that limit as its witness. The witness is the strictly finite positive set of couplings in PO5 and the exact fraction above.

## 7. Complete code review and two-route replay

The rational class uses BigInt numerators and denominators, normalizes the denominator sign, reduces by the greatest common divisor and performs exact arithmetic. The graph's bit masks are U=3, S=116 and T=904; they are disjoint and their union is the full ten-bit mask 1023. The deletion loop removes precisely the intended blocks.

Route A implements the derived analytic variance formulas without floating-point evaluation of atanh. Route B independently enumerates spin configurations of each induced domain. For each retained agreeing edge it multiplies the spin weight by (1+t_e)/(1-t_e)=exp(2J_e), while a disagreeing edge contributes one. This differs from the standard Gibbs weight only by the same positive product of exp(-J_e) over retained edges for every configuration, which cancels between numerator and denominator.

A deleted vertex has spin-array entry zero; an edge is used only when both endpoints survive. The source sum uses the original coefficient array and these zero entries, exactly implementing restriction of f. Thus Route B does not use the leaf-integration formulas or the effective-path identities. There is no missing normalization from deleted edges and no change of source profile.

The eight configuration counts are 1024,256,64,16,64,16,4,1, respectively, totaling 1445. The empty induced graph has its one empty configuration and zero source variance. JavaScript's integer arithmetic for these small indices and source sums is exact; all potentially large rational arithmetic is BigInt.

I replayed the complete frozen driver in pure V8 after replacing only the terminal printing expression by returning run(). Every variance equality assertion passed, both full integrands agreed and the strict-negativity assertion passed. Serializing the returned output with two-space indentation and one final LF gave exactly the frozen 1,860-byte output and its SHA256 and Git blob identity in section 2.

Both routes use the same rational arithmetic class, which was read and checked, and the original driver aggregates their answers using the same integrand function. The independent analytic reconstruction and my additional unsymmetrized aggregation above address those shared parts. This review does not describe the replay as an independent enumeration of current configurations. The current-law positive-probability assertion is proved analytically by the explicit record in PO7.

## 8. Strict source positivity and the precise obstruction

At fixed couplings, each induced-graph V_A is a quadratic polynomial in the source coefficients. Each L and J is therefore quadratic; multiplying by the two mass factors makes I_f a polynomial of total degree six. Its strictly negative value at the displayed weights persists in an open neighborhood. Assigning both gate weights a sufficiently small positive value consequently gives strictly positive weights at all ten vertices while preserving the negative sign.

The graph, the current law and the particular positive-probability record are unchanged under that alteration of the observable coefficients. No explicit numerical threshold for the new gate weight is needed for the stated existence result, and no fixed threshold is asserted.

The example disproves universal pointwise nonnegativity of the complete source-weighted SM15 integrand on finite ferromagnetic graphs. It does not show that its vacuum expectation is negative: the other partitions retain their original probabilities and their contributions must be included. The construction's positive-probability witness alone supplies no quantitative lower bound on its share of that expectation.

It is also not a homogeneous critical cubic model. Its graph contains triangles and its positive coupling strengths differ substantially. The review therefore does not infer even a pointwise counterexample under the special critical cubic law. Its logical conclusion is exactly the failure of a universal finite-graph pointwise proof route.

This is compatible with SB's proved fourth-Ursell coupling monotonicity and nonnegative cross loss. The obstruction concerns a different mixed deletion expression built from second moments. No failure of that clock theorem, negative average B_f, negative average R_f, failure of SM22, or failure of a conditional second-moment conjecture follows.

## 9. Final canonical binding and complete reread

The final canonical own work/weighted-partition-sign-obstruction.md was freshly fetched and read in full, all 150 LF-terminated lines: 11,900 UTF-8 bytes, SHA256 662305eac106b16e6b8c8a1b69b18cea4a388963deca16e620893d877f99db21, Git blob eff303c02740e20581d41f709509928d14899302.

The complete five-replacement binding was also read and independently checked: 5,661 bytes / 43 LF, SHA256 837de5bd94a887971fd94e75157b5b6b5aeb95acc1ce5644b55830e3295124fd, Git blob 355bc6f2f2f05c1b51ccca766c837e04cf299f62. Each old fragment occurs exactly once in the sequential forward application. Applying all five replacements produces every byte of the final canonical; applying their inverses in reverse order recovers every byte of the frozen raw object.

The edits update authorship and review provenance, driver and output navigation, the actual published SM source, the arithmetic-class source link and the subsequent limited storage history. I read every resulting paragraph. None changes a definition, formula, probability law, graph, source coefficient or assertion about the sign.

All twelve displayed mathematical blocks and all twelve PO tags remain byte-identical and in the same order. The new source links use the actual commit 511bb633b9fea4a6377ec56cbca23174b99c7188. In addition to the direct SM path verification recorded in section 2, I directly fetched its checks/collision-remainder-exact.js path at that commit and verified the returned blob 14c4eb489c99f4f248e95da52340fb412cf55507, 6,209 bytes and SHA256 2212dbc7d4457275379903e52a60d8607aed517d365ff1919615ffa70be89fbb. This is the already fully read arithmetic source, with no mathematical alteration.

The final canonical receives the same PASS verdict. These metadata and reversible-edit checks supplement the independent proof reconstruction and complete final reread; they do not replace them. The review binds these exact objects and does not assert a future batch33 publication, review the future source index or overview changes, or adopt any later revision.

## 10. Remaining problem

The established obstruction is exact, finite and realized by the original Ising current law: the fully weighted partition integrand need not be nonnegative on every record. The missing estimate is still an averaged bound for the squared-variance-loss difference, with the original source and collision normalization, at the required critical scale. No such averaged estimate or counterexample is supplied here.

The conditional susceptibility-scale second moment, its lower-tail consequences under an additional premise, a positive Binder amplitude and the original non-Gaussian conformal scaling-limit goal remain unresolved. This review adds no conclusion beyond the finite pointwise obstruction and its stated continuity extension.
