# Complete nonauthor review prefix: actual boundary parity and vacuum two-edge cuts

Review date: 2026-10-09 UTC. Unit: **Ising 3.3.2**. Reviewer: **batch85_energy_bridge**. Reviewed authors: **batch85_global_frontier and root**. This is the complete mathematical review prefix for the exact actual raw below; canonical publication and final binding are separate future checks. No new object or repository path is authorized by this review text.

**Verdict: PASS for the exact stated finite-graph identities, fixed-window critical passage and conditional original root-mass criterion; zero required corrections.** The uniform physical estimate ABP22 remains a hypothesis. No Binder floor, original NS information upper bound, pure-power field limit or full conformal-limit conclusion is certified.

## 1. Exact object, independence and reading scope

The actual reviewed raw is Git blob **7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1**, repository TheorySwampland/ising-model: **38534 UTF-8 bytes / 408 literal LF**, SHA256 **1d4789ee50fbfba1b3654d8b2f26b151fc0bb3d8d0dce91495abdf523b6d5a6e**. The complete actual body was fetched, its whole identity matched, and all LF1–408 were read, including every display ABP1–ABP29, the sources, self-audit and historical freeze paragraph. The manuscript's source checkpoint is **1b13e762a9e22e6ad3301324844fcd07a5fa73c1**.

Before receiving this frozen actual object I had not contributed to ABP's construction, drafts, proof steps or correction choices. My prior exposure consisted of root's title, object identity and list of issues to audit in the assignment. That was a synopsis, not an author consultation. I subsequently read the actual complete proof and direct sources and reconstructed the arguments below. I am an author of the separate RS, SRT and STA work, and was the nonauthor reviewer of the unrelated NRC proof; none is a proof role in ABP. Root's and global's ABP reconstruction remains coauthorship and is not counted as an independent vote. This review supplies one complete nonauthor role for this exact raw, not a second vote on any of its sources.

The complete direct source bodies were independently fetched and read in full by this reviewer:

| Source | Actual Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| NBB, own work/fk-cut-edge-response-and-boundary-density.md | a7c5b53b65038c8622b00f07b9a0700e39e3014c | 24590 / 372 | 9464b2d7fe8583b778f666c44702a3164507057cbd5b587d1d7526a25c801cf9 |
| FBR, own work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | 28997 / 312 | d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 |
| SPC, P335 work/single-positive-component-capacity.md | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | 23400 / 329 | ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1 |
| SCO, P335 work/single-current-occupancy.md | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9 | 21081 / 460 | a9f495d7a02ec9c7dcdaaf86ba74a553eca7abeaa976fa39ddd4fe686d3fea34 |
| PT, P333 work/single-current-positive-component-prediction.md | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | 19428 / 241 | be5bb8983baa2acb4712899459051ad18fad4468134a089de82aede881531edf |
| FPC, Legacy work/fk-parity-cut-transfer.md | d40c54effbbbb0e5a0385daa1227fd38699ff160 | 17869 / 186 | 8be4dc1d94eac42b848695de45f5704d56e05e32ae27f88295d6ef7d4fa95a8e |

Own means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/; P335 and P333 use the corresponding 3.3.5 and 3.3.3 unit paths; Legacy is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/. These are whole-body reads, including the parts used only for overlap and scope. They do not constitute new full reviews of every theorem or ancestor in those files. In particular, FBR's BS/CM/FRA ancestry and NBB's SQ ancestry are not newly adopted wholesale by this review. ABP uses FBR's exact completion identity and displayed fixed-c susceptibility bound and NBB's exact interpolation; those direct arguments were checked completely.

The actual root AGENTS.md was fetched and read in full: a25aef365903faa0f4faed1f8b6255385620b25d, 997 B / 30 LF, SHA256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. AGENTS2 was not read.

Primary sources were directly opened and their stated relevant sections read, with these narrower scopes:

- Aizenman, *A geometric perspective on the scaling limits of critical Ising and phi4_d models*, arXiv:2112.04248v3, https://arxiv.org/html/2112.04248v3: actual HTML LF325–404, including expansion, Lemma 5.3, the squared-connectivity formula and the avoided-intersection covariance formula. This is standard switching context, not a full-paper review.
- Duminil-Copin, *Random currents expansion of the Ising model*, https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf: actual PDF-text LF205–282 and LF530–610, including nonuniform factorial weights, spin expansion, Lemma 3.1 and the GKS interpretation. The displayed adjacent high-temperature expansion LF283–353 was also read. No full-paper or cited-ancestor audit is claimed.
- Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, arXiv:2404.05700v2, https://arxiv.org/html/2404.05700v2: actual HTML LF259–292, definitions and the explicit multigraph involution. Its scaling estimates are not an input to this review.

No external primary numerical result is used. Historical checker outputs appearing in SCO and FPC were read as source history only; no checker was executed and those outputs are not evidence for the present verdict.

## 2. ABP1–ABP4: normalization and unequal-domain affine counting

I first verified the normalized partitions. Taylor expansion on each physical edge yields a product of \(j_e^{n_e}/n_e!\). Summing each spin kills odd total powers and contributes two when its power is even. Thus \(Z_U^B/Z_U=G_U(B)\), with \(Z_U=2^{-|U|}Z_U^{\rm spin}\), and an isolated vertex has vacuum partition one. Infeasible source sums remain zero; no probability with such a denominator is needed.

For a fixed labeled multigraph on S with m copies and c connected components, including isolated vertices, the binary incidence map has rank \(|S|-c\). On each connected component a spanning tree spans exactly the even vertex vectors. A prescribed source set Q is feasible precisely when its restriction to each component has even cardinality, and every feasible fiber has \(2^{m-|S|+c}\) elements. This verifies ABP2 for empty S, isolated vertices, disconnected graphs and parallel copies.

For ABP4, I independently kept the forced colors in both products. Write \(D=H\setminus A\), \(S=A\setminus K\), and fix an everywhere even total multigraph M. For each decomposition into two integer currents, its factorial product equals \(w_H(M)\) times the number of assignments of its distinguishable copies to the two colors.

In the denominator \(Z_HZ_S\), every copy outside \(E(S)\) is forced to color 1. The freely chosen color-2 copies inside S must have zero boundary. Their number is the nonzero homogeneous-fiber count from ABP2. The total M is even, so color 1 then automatically has zero boundary too.

In the numerator \(Z_AZ_{H\setminus K}\), a K–D copy is forbidden in either color. If none exists, K-internal and K–S copies are forced to color 1, and D-internal and D–S copies to color 2. Even total degrees ensure the constraints at K and D. Inside S the color-2 boundary must equal the parity of its forced S–D incidence. ABP2 makes this affine fiber either empty or exactly the size of the denominator fiber. Its feasibility is exactly ABP3, using components of M[S] and actual multiplicity parity. The fixed-M numerator therefore equals its denominator weight times \(1_{\mathcal E_{A,K}}\). Nonnegative summation proves ABP4.

This proves the ratio as a probability on the stated H-plus-S vacuum law, without applying a same-domain lemma to the wrong pair of domains. The identity \(|A|+|H\setminus K|=|H|+|S|\) separately checks that all spin normalization powers of two cancel. K need not be connected for the algebraic ratio; the manuscript restricts to positive FK support exactly when a completion density is interpreted. I found no omitted source, parity or domain case.

## 3. ABP5–ABP9: actual completion cost and the fixed-coordinate critical passage

The full FBR proof retains the uncancelled edge exponential in its root-set density. Its FBR5 is precisely
\[
 e^{-L_A^H(K)}
 =e^{-\sum_{e\in E(K,H\setminus A)}j_e}
       \frac{Z_AZ_{H\setminus K}}{Z_HZ_{A\setminus K}} .
\]
I checked the connected internal FK factor, isolated-vertex normalization and boundary edge exponential in that source. Combining this exact expression with the newly proved ABP4 gives ABP6 with the sign \(d-\log p\). In particular the direct term is not absorbed into the event probability. NBB9–10 then identifies the remaining nonnegative mixed-response integral with \(-\log p\).

Setting every first-current count on \(\partial_HA\) to zero forces ABP3, whatever the second vacuum on S does. Its probability is the vacuum partition ratio after these edge couplings are set to zero. This is also the original spin expectation of \(\exp(-\sum_{\partial_HA}j_e\tau_e)\), which is at least \(\exp(-\sum_{\partial_HA}j_e)\) because \(\tau_e\le1\). This verifies ABP7, strict positivity, and the stated limitation to a surface-sized bound.

The passage in Section 4 of ABP is correctly confined to finitely many coordinates. For fixed T,K, the event reads only counts internal to S and on the finite cut from A to its complement. Its tested connectivity lies in the fixed vertex set S, not in the complete infinite current. Once the outer box contains all neighbors of A, the coordinate list is unchanged.

For a fixed finite coordinate set F, the generating function of the first current is the original finite-spin expectation of the bounded local observable
\(\exp(\sum_{e\in F}j_e(z_e-1)\tau_e)\). The spin limit supplies its limit for every \(z\in[0,1]^F\). Differentiating the finite partition sum gives the first-moment bound
\(E\sum_{e\in F}n_e=\sum_{e\in F}j_eG_H(e)\le\sum_{e\in F}j_e\).
Hence the count laws are tight on \(\mathbb N^F\). Each subsequential limit has the same discrete multivariate generating function and is therefore the same probability law. On a countable space, tight pointwise convergence upgrades to total variation by first restricting to a finite set carrying uniformly high probability and then summing the pointwise differences there. This checks ABP8 without claiming stochastic monotonicity of currents.

The second current is still sampled independently on the fixed finite induced graph S. Product total variation passes the event probability even though its counts are unbounded. Consistency supplies the local infinite vacuum law. Even degrees at each fixed vertex survive because its incident coordinate list is finite. The uniform fixed-T lower bound from ABP7 prevents a zero limit. Therefore continuity of \(-\log\) and FBR's already fixed-domain ratio limit prove ABP9, on the same actual cost. No infinite partition quotient or connectivity-continuity assertion is required. There are only finitely many K at fixed T, so the stated bounded FK averages also pass before T varies.

## 4. ABP10–ABP13: full reconstruction of the vacuum two-edge-cut factor

For distinct edges \(e=\{a,b\}\), \(f=\{c,d\}\), let \(D_{ef}=\partial e\triangle\partial f\). The switching count for a fixed total multigraph of this boundary compares a color-2 source fiber \(\{c,d\}\) to its empty-source fiber. It is feasible exactly when c and d are connected in the total multigraph. Keeping the original factorial weights gives ABP10:
\[
 \operatorname{Cov}(\tau_e,\tau_f)
 =G(D_{ef})\,{\bf P}^{D_{ef},\varnothing}(c\not\leftrightarrow d).
\]
This formula uses symmetric differences and remains correct for distinct edges sharing a vertex. If an undivided source sum is zero, it is kept zero instead of dividing by it.

In the undivided covariance sum insert one copy of e and one of f into the first current. Its source becomes empty, since its old source was \(D_{ef}\). For distinct edges the exact factorial relation is
\(n_e n_f w(n)=j_ej_fw(n-1_e-1_f)\).
The new disconnection event is tested after those selected copies are removed. This proves ABP11 with its factor \(n_e^{(1)}n_f^{(1)}\), not an unweighted event asserted prematurely.

I checked the reduction of this factor carefully. Let U be the component of c after the two selected copies are removed. The removed f copy crosses the cut of U. No remaining copy crosses it. Since the original total vacuum multigraph is Eulerian, its total cut multiplicity is even. The only other removed copy is e, so e must also cross. There are exactly these two crossing copies, and no copy of either physical edge can remain: their endpoints are on opposite sides of the cut. Thus \(N_e=N_f=1\) and the polynomial factor in ABP11 is one.

Conversely, on the event in ABP12 these two unique copies form the same two-edge cut. Each of the two currents has even cut parity; hence the two copies must both belong to one color. Interchanging the independent identically distributed current colors swaps the two possible color assignments and preserves their weight. Exactly half the event therefore contributes to ABP11. This proves
\[
 j_ej_f\operatorname{Cov}(\tau_e,\tau_f)
 =\tfrac12{\bf P}^{\varnothing,\varnothing}(\mathcal P_{ef}).
\]
The proof does not require the four endpoints to be distinct. It also implies symmetry under exchanging e and f, because after deleting the two copies the two endpoints of e are separated by the same cut.

The diagonal is separately and correctly handled in ABP13. Switching two equal two-point sources to two empty sources gives
\(G(a,b)^2={\bf P}^{\varnothing,\varnothing}(a\leftrightarrow b)\).
Since \(\tau_e^2=1\), its variance is the complementary probability. There is no illicit use of the two-edge formula with \(e=f\), nor a lost contact term.

## 5. ABP14–ABP18: exact coefficients, common edges and the axes

I read NBB's complete cut-only interpolation proof. At \(u=0\) the interacting block K is disconnected from its complement; edges internal to K remain coupled. An outer edge incident to K has zero spin-product expectation by the independent zero-field block mean, while every other outer edge has its genuine induced-complement correlation. This validates the exact NBB8–10 input used by ABP.

With \(O=\partial_E B_T\), \(B=\partial_EK\), the actual couplings are
\(j_g=\beta t^{1_{g\in O}}u^{1_{g\in B}}\), and \(j_f=uJ_f(t)\) for \(f\in B\). The NBB coefficient for an ordered pair \((e,f)\in O\times B\) is \(\beta J_f(t)\). The lists themselves are unoriented physical edge sets. Distinct ordered pairs stay distinct in the double sum; no additional symmetry factor is inserted when both edges belong to both cuts.

For \(e\ne f\), direct division of ABP12 gives
\[
 \frac{\beta J_f(t)}{2j_ej_f}
 =\begin{cases}
 1/(2tu),&e\in O\setminus B,\\
 1/(2tu^2),&e\in O\cap B.
 \end{cases}
\]
For \(e=f\in O\cap B\), the original diagonal coefficient is \(\beta J_e(t)=\beta^2t\), with coupling \(j_e=\beta tu\). These three disjoint cases reconstruct every term of ABP15 and its factors exactly.

After first deleting the e coupling, the elementary one-edge spin identity gives
\(G_e=(\tanh j_e+g_0)/(1+\tanh j_e\,g_0)\), with \(g_0\ge0\). Hence
\(\operatorname{Var}(\tau_e)\le\operatorname{sech}^2j_e\).
Integrating the resulting common-edge bound first in u gives \(\beta\tanh(\beta t)\), and then integrating in t gives \(\log\cosh\beta\). This verifies ABP16, including the direct \(\beta N_T(K)\) term remaining in the total completion cost.

The apparent singularities on the axes are paid, not suppressed. GKS and Cauchy–Schwarz give \(0\le\operatorname{Cov}(\tau_e,\tau_f)\le1\), so ABP12 implies \(r_{ef}^H\le2j_ej_f\). Each probability term with its coefficient is consequently at most \(\beta J_f(t)\le\beta^2\), exactly the corresponding original covariance bound. Finite cut lists give finite integrals. Zero-axis values may be assigned using the original continuous finite-spin integrand; no division by a zero coupling occurs.

At fixed T,K,t,u, each weakened free spin moment has its actual outer-box limit. The covariance is a difference of convergent moments, so ABP12 determines the numerical limit in ABP17. It is not necessary to pass a global infinite-current cut event through local convergence. The same bounded original integrands justify dominated convergence on the fixed square, giving the limiting version of ABP15. If \(O\cap B\) is empty, the diagonal and \(u^{-2}\) terms are absent, which is precisely ABP18. The manuscript correctly distinguishes this same-domain double-vacuum experiment from the H-plus-S probability in ABP9.

## 6. ABP19–ABP25: the original root mass, obstruction first moment and sufficient criterion

The root law was checked against both FBR and NBB. It is the free FK root cluster in the actual full cube \(B_T\), biased by the hard-box mass \(W_R(K)=|K\cap B_R|\) with denominator \(\chi_{R,T}^{\rm f}\). It is neither the Gaussian spin source nor a squared-cluster mass bias. Positive support consists of connected K containing the physical root. The fixed choice \(T=cR\), \(c\ge\max(16,2C_B)\), gives \(1-\delta_{R,T}\ge1/2\) by the explicitly retained FBR24 estimate; c is not allowed to grow with R without new constants.

Given such a K, sampling the original infinite vacuum independently and the second vacuum on the actual induced complement \(B_T\setminus K\) is a legitimate joint probability. Conditioning on K does change the second domain, exactly as stated. Substituting ABP9 inside this original root-mass expectation gives ABP20 with \(e^{-\beta_cN_T(K)}\). No stochastic comparison of whole currents or resampling under another root law is used.

For ABP21, the case \(I_{\rm dir}=1\) forces event failure and gives obstruction count one. If \(I_{\rm dir}=0\), the total crossing multiplicity of the finite vertex set A is even because all its current degrees are even. With no K–D counts, this is the S–D multiplicity. Thus the number of M[S] components with odd exterior incidence is even. A failed parity test has at least two such components, proving \(1_{\mathcal E^c}\le O_{\rm odd}/2\) on that case. Isolated S vertices are included. The argument passes to the local infinite-current law using only finitely many incident edges. The count is bounded for fixed A, so the conditional first moments used next are well defined.

Under the three explicitly assumed conditions in ABP22, the conditional mean of \(p_T(K)\) on \(\Gamma_R\) is at least \(\epsilon\). This directly gives
\(\Lambda_{R,T}\ge p_0 e^{-\beta_c n_0}\epsilon\).
For \(0\le p_T\le1\), if q is its conditional probability of being at least \(\epsilon/2\), then its mean is at most \(q+(1-q)\epsilon/2\). Therefore \(q\ge\epsilon/(2-\epsilon)\). Combining this event with \(N_T(K)\le n_0\) gives exactly both bounds in ABP23. These are derived consequences of the obstruction criterion, not an assumed bounded-cost quantile restated as a theorem.

FBR26 uses the original infinite FK root-mass law on the left. Its exact prefactor \(1-\delta_{R,T}\) converts the first bound to ABP24, including the last factor \(1/2\). The manuscript retains all-real versus selected-scale distinctions and does not silently intersect a new family with an old one.

Finally, for fixed K the conditional auxiliary density is \(1_{\mathcal E}/p_T(K)\). Its logarithm is constant \(-\log p_T(K)\) on its support, proving ABP25 directly. This is a conditional-event relative entropy for the stated auxiliary two-current law. It is not a mutual-information identity or an odd-spin posterior-energy lower bound for the original field.

## 7. ABP26–ABP29: complete analytic geometry checks

On a tree, specifying one root spin and the edge products determines every spin. The zero-field weight therefore makes the edge products independent with their stated means, and \(Z_H=\prod_e\cosh j_e\). Cancelling these factors in ABP5 leaves only K–D edges, each contributing \(j_e+\log\cosh j_e\). This proves ABP26 even for disconnected induced A and S. Every vacuum-current count on a tree edge is even, by the parity of the cut it defines. Hence the distinct-edge cut event is impossible. With no direct K–D edge the boundary event succeeds and the completion cost is zero. The uniform-coupling identity \(j+\log\cosh j=-\log(1-\tanh j)\) agrees with FBR's actual pendant calculation.

On a single cycle, the only even edge subsets are the empty and full cycles. This gives ABP27. If K and D are nonempty and have no direct edge, all three smaller induced graphs in the numerator/intersection are forests. The hyperbolic factors cancel, leaving \(p=(1+q)^{-1}\), \(L=\log(1+q)<\log2\). This includes disconnected smaller induced sets and retains the zero direct term.

For distinct cycle edges, I differentiated \(\log(1+\prod x_g)\) twice. Each \(\partial_{j_e}x_e=1-x_e^2\), and the mixed logarithmic derivative is precisely ABP28. I also checked the separate current weight: uniqueness of the e and f copies makes one entire cycle parity odd in one color and even in the other. The e,f weights are \(j_ej_f\); the remaining edge factors are \(\sinh j_g\cosh j_g\); exchanging the odd color gives factor two. Division by \(Z_H^2\) gives exactly twice \(j_ej_f\) times ABP28. This independently checks the half factor analytically, including adjacent cycle edges.

For the cubic cactus, I checked every declared coordinate adjacency. Each square at x-coordinate \(3i\) meets the spine only at \(v_i\). Its two added side vertices differ by two coordinate steps, and distinct squares have x-separation three, so there are no extra nearest-neighbour edges. The graph is induced, connected and has maximum degree at most four. In A, the side vertices are pendants and K is the connected spine containing zero; closing their crossing edges and opening a spine connection makes K an exact FK root set with positive probability. K has no edge directly to D.

S consists exactly of the \(2m\) isolated side vertices, so its second vacuum is identically empty. An even subgraph on H independently chooses each entire square, while every spine edge has even parity. This proves the partition product in ABP29 and the ratio \((1+\tanh^4\beta_c)^{-m}\). Each odd square gives exactly two odd-incidence components of M[S]; even squares give none. The parity choices are independent with probability \(q/(1+q)\), so the stated binomial obstruction count is correct. One square gives a nonvacuous first-moment criterion, while increasing m gives an unbounded actual cost despite zero direct term.

This is a genuine finite induced cubic shape with an irregular A and prescribed K. It is not the original full-box root-mass experiment. Accordingly it refutes only a bound deduced from zero direct term, finite degree or cancellation alone, not ABP22 for \(B_T\). I also checked the two mutual-information diagnostics: the ends of a three-vertex positive-coupling path have nonzero correlation and positive mutual information although the separated completion cost is zero; on a cycle, separation by S gives zero conditional spin mutual information while the stated completion cost is positive. These support the manuscript's distinction between the exact auxiliary entropy and spin information.

## 8. Source attribution, overlap and remaining obligations

The adopted finite algebra and normalization are consistent with the actual full sources. SPC7–8 and SCO Section 4 already use the overlapping-domain ratio and GKS supermodularity. PT6–11 already distinguish restricted and full vacuum exteriors. FPC already proves affine parity-feasibility/rank formulas and conditional cut certificates with their own source-weighted law. ABP credits these mechanisms, and its new experiment keeps a different exact completion numerator, conditional current pair and hard-box root-mass denominator. I found no silent use of one source law as another.

The primary readings support the expansion, switching and positivity mechanisms in the stated standard scope. The Aizenman HTML switching statement's coupling wording is not needed to justify arbitrary real nonnegative couplings: ABP supplies its own explicit factorial counting with matching shared weights, and the nonuniform expansion is also directly present in the Duminil-Copin source. This is adequate attribution without claiming a newly extended general switching theorem.

This is a bounded direct-source overlap audit, not certification of global novelty. The earlier numerical reports in some legacy inputs, the authors' searches and the authors' self-audit are not independent evidence for this verdict. The reviewed proof itself supplies the finite calculations.

The result gives a probability interpretation of the actual boundary-completion remainder, a distinct same-domain vacuum cut representation of its edge responses, and an explicit sufficient condition on the original root-mass law. It does not prove the needed scale-uniform obstruction estimate. Local current convergence is fixed-window convergence; it is not a growing-window rate. The separate infinite-event identification for ABP17 is expressly not claimed. Whole-current containment, the failed original-G majorant and a growing outer ratio \(c_R\) cannot be substituted for ABP22.

No original NS record is identified with these auxiliary current pairs. No RS/STA q-only or weak-source argument is imported. No positive fixed critical Binder amplitude, all-real pure-power normalization, full-mesh uniqueness, non-Gaussian mixed-moment limit or complete OS/Möbius conjunction follows from this manuscript. The original problem remains open, consistently with its source checkpoint.

## 9. Final mathematical disposition and preservation boundary

All ABP1–ABP29 were checked in full, together with their declared limit order and direct source identities. I found **no required mathematical, normalization, source-attribution or scope correction** for the exact raw identified in Section 1. My verdict is **PASS within its expressly stated scope**, with ABP22 still unproved on the original physical scale family.

This complete review prefix is authored by the nonauthor reviewer, held with a separate complete backup, and frozen before any requested immutable preservation. It contains the mathematical verdict, source receipts and complete reconstruction; it is not merely an intake checklist or a synopsis. No mathematical program, simulation, finite-spin/current enumeration, numerical fit or inherited checker was run. Only read-only source access, text navigation and cryptographic identity checks were used.

No canonical body or navigation map has yet been supplied to this reviewer. A later final binding must separately fetch and check the actual raw, this exact prefix, the canonical body and its reversible navigation map. The final review must preserve this prefix byte for byte before appending that binding. This prefix alone certifies no subsequently changed body, no second independent vote on an ancestor, and no repository path/tree/commit/ref operation.

## 10. Final binding to the actual canonical and reversible map

Binding completed by the same nonauthor reviewer, batch85_energy_bridge, on 2026-10-09 at 09:32:58 UTC. The entire preceding **27347-byte /171-LF actual review prefix** is preserved byte for byte. This section is a subsequent binding record; it does not rewrite the mathematical review or retrospectively change its reading scope.

All four objects were freshly fetched in full from TheorySwampland/ising-model at 09:32:11 UTC. Each complete UTF-8 body matched its literal-LF count, SHA256 and Git blob identity, with no CR and a terminal LF:

| Binding object | Actual Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| Author raw | 7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1 | 38534 / 408 | 1d4789ee50fbfba1b3654d8b2f26b151fc0bb3d8d0dce91495abdf523b6d5a6e |
| Complete review prefix v2 | 8cc23840bef1b63a3e307f5c06332cadc1cdf082 | 27347 / 171 | 6315ac6badb9448634030684b8752727d7e5b8d4ec4061a261d7162aa02c447a |
| Canonical | 7f303d950f1ecd71fd5c98deed030c4b63536941 | 39505 / 408 | 9e22b26e28081d05a5680e74f33a6f65eb5afec4d4a32093dc93426ba787dbfd |
| Reversible navigation map | 1b8bc9a2f4bc8fc3a53306589aeb79287267fa9c | 6392 / 101 | e3e247f358b94de098eed9869d9e1a4049db0bdeecaf3cb37b9aba548ea9d3da |

The freshly fetched raw equals the exact whole body reviewed in Sections 1–9. The freshly fetched prefix equals both its frozen v2 body and its separate complete backup. Its actual preservation occurred once: the attempt was registered at 09:30:58 UTC, creation returned its exact identity at 09:31:06 UTC, full actual fetch and equality checks completed at 09:31:14 UTC, and its complete LF1–171 readback finished at 09:31:17 UTC. The canonical LF1–408 and map LF1–101 were then read semantically in full for this binding, completed at the time stated above.

I applied each of the map's two replacements to the full actual raw and inverted each on the full actual canonical. Each forward anchor and inverse anchor occurs exactly once. The complete forward body equals the canonical, and the complete inverse body equals the raw. Their line counts agree, and their only differing lines are **LF3 and LF408**. On both lines the canonical retains the complete original line as its prefix and appends later history or review navigation. All **29 complete mathematical display blocks** occur in the same order and are byte-identical. No source entry, mathematical premise, conclusion, law, coefficient, quantifier or limit-order instruction was repaired or replaced.

The LF3 addition links the complete nonauthor review and explicitly places the earlier pending-review wording at the author-freeze stage. LF408 appends the actual raw and prefix preservation identities and dates and distinguishes canonical binding from later repository publication. These additions accurately clarify historical tense; they do not turn a coauthor check into an independent vote. The map's root reading receipts and later peer-intake boundary record root's separate work. I do not adopt those later reports as new premises, claim to have reviewed them, or increase the direct source scope recorded above.

For precision, the only pre-save change to this review was the reviewer's own cactus-degree wording. The complete uncreated v1 was 651a5a6a8bd08d66cbea98f07aba1976450c8ff1, 27339 B /171 LF, SHA256 b7c90d39c504b6bc6d1147f8b2b06f1e7c8ff6abf4bb807eb76b3b57fea41710. Exactly once, the sentence “The graph is induced, connected and has maximum degree four.” was replaced by “The graph is induced, connected and has maximum degree at most four.” The author raw already stated the correct upper bound; at m=1 equality to four need not hold. This reviewer correction was made before the v2 prefix was saved, and its full forward and inverse histories and both complete backups remain preserved. It is not a required correction to ABP and does not alter the PASS verdict. The v1 review prefix was never created as an external object by this reviewer.

**Final binding verdict: PASS for the exact canonical identified in the table, with zero required corrections to the author raw.** The conditional and fixed-window scope in the unchanged review prefix remains in force. In particular, the original-model scale-uniform estimate ABP22, the original NS information interface, a Binder floor and the full non-Gaussian conformal scaling-limit target remain unproved here. This is one complete nonauthor review with a subsequent exact binding, not two independent reviews.

The map designates work/actual-boundary-parity-completion.md and work/review-actual-boundary-parity-completion.md within this unit. This binding certifies the exact objects and their reversible relationship; it does not certify a later repository path, tree, commit, ref or Forum operation. The complete final review, beginning with the actual prefix and ending with this suffix, is frozen with a separate complete backup before any separately authorized final-review preservation.
