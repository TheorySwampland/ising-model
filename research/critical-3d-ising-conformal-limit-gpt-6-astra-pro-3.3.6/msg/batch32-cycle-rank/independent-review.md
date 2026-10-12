# Complete independent review of bounded block cycle rank and native retention

**Unit:** Ising 3.3.6. **Reviewer:** /root/noncollision_response_review. **Date:** 2026-10-12 UTC.

**Verdict: PASS for the complete stated KR1–28 scope and all unnumbered extensions, assumptions and limitations. Required corrections: 0. Optional corrections: 0. Blocking defects: 0. Unresolved claims within the stated proved scope: 0. Candidate proof repairs supplied by this reviewer: 0.**

This is one complete independent nonauthor review of the frozen [main](inputs/bounded-block-cycle-rank-native-mass.md), not a vote inherited from CB, GS or SL. The theorem gives a uniform free-graph covariance bound under the stated per-block cycle-rank cap, and the critical application gives the stated loss and nonnegative-family cost under the actual ordinary two-replica law. Its non-elementary critical inputs are the exact GS conditional-sector contract and the stated consequence of SL5. Neither a positive native response nor the original non-Gaussian conformal scaling limit is proved.

## 1. Exact object, independence and completed reading

The reviewed author is **/root**, the sole developer of this KR manuscript. The author freeze is dated **2026-10-12 16:19:01.268535 UTC**. The two principal identities are:

| Frozen object | LF / bytes / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| bounded-block-cycle-rank-native-mass.md | 284 / 22,224 / 0 | 39551043b2ef0ad40a1efcdecf951bec52110acafe746b965d2c33da241b0324 | 28b090b68f902e85d812390ea0d15b78effea44c |
| author-freeze.json | 244 / 7,403 / 0 | adc72c048f44e1d07fe3e27226817d98c6edbb4ea80c7c0311413277199d6f4c | ea547204cbce734b3b95d075f15102719abc1f59 |

I read the complete main, LF1–284, and every paragraph and formula KR1–28. I also read the complete source ledger, source manifest, review request, both checkpoints, source-byte bindings, remote-source records and author freeze. Those nine unique main/formation bodies total **1,051 LF / 65,940 bytes**. The initial audit independently verifies **37 declarations over 15 distinct input files**, the complete fourteen-item author-freeze inventory, six retained/canonical-local source relations, and fifteen saved exact reviewer copies. All match.

All six operative source bodies were freshly fetched read-only through the GitHub plugin at immutable commit **6e8d611d948f763d39df4cc336813ea020f6e668**. I read all six complete returned bodies: CB 235 LF, CBR 181 LF, GS 366 LF, GSR 224 LF, SL 184 LF and SLR 172 LF, totaling **1,362 LF / 113,987 bytes / CR0**. Their returned blobs equal the independently recomputed Git blobs, and every body matches the frozen author source, saved reviewer input and canonical local repository file. One combined GS/GSR display clipped part of GSR; the complete untruncated LF1–120 and LF121–224 readings replaced it before any complete GSR-reading claim.

The [source-reading ledger](source-reading-ledger.md) records the full ranges, source identities, actual operative contracts and excluded primary/ancestor readings. The whole returned bodies and structured responses are retained. These byte records identify the text; the analytic reconstruction below supplies the mathematical assessment.

I had no role in proposing or developing the KR proof and first received it as this frozen review object. My earlier separate CN development used GS/GSR, which is a disclosed source-reading history, not KR authorship. CN is expressly not a KR input and is not used here. Prior NPR and peer-intake work is separate. Root's earlier CB authorship and GS coauthorship are disclosed source roles; root supplies no independent KR vote. No supplemental reviewer was used. No candidate repair, replacement proof needed to cure a gap, or new missing hypothesis was supplied.

## 2. Graph class and cycle rank: KR1–KR2 and the definition

All graphs retain the manuscript's actual nearest-neighbor embedding in \(\mathbb Z^d\), with fixed finite dimension, zero field, finite nonnegative strengths and a fixed cap \(J_*\). The positive-edge graph is the one used for distance, components and blocks. A zero-strength edge contributes no interaction and is correctly deleted for these purposes. Isolated vertices remain legitimate spins and contribute their diagonal variance.

The connected-block convention in the opening definition is the standard one: nontrivial blocks are maximal connected subgraphs with no cut vertex, bridges are two-vertex blocks, and isolated vertices require no nontrivial block. For a finite connected graph, the cycle-space dimension is \(r=|E|-|V|+1\). To check the identity and its use here, choose a spanning tree. Each non-tree edge gives its unique fundamental cycle; their chord indicators are independent, and every even edge subset is determined by its chord indicators because an even edge subset of a finite tree must be empty. These fundamental cycles thus form a basis with exactly \(r\) members.

A biconnected subgraph cannot cross an articulation separating two ambient blocks: if it met both sides, that articulation would separate the subgraph as well. It therefore lies in a single ambient block. Its even-edge space extends by zero injectively into that block's even-edge space, so its rank cannot exceed the containing rank. A new bridge has rank zero. This proves the claimed deletion closure, including deletion of vertices or zero-strength edges, and the equivalence between testing a finite graph's own blocks and testing all its finite subgraphs.

The countable definition quantifies over finite subgraphs from the outset. It neither assumes nor needs a decomposition into infinite blocks. Each finite induced piece used later remains in the same \(\mathcal C_k\).

For \(J_*>0\) finite, \(0<\tau,q<1\), so \(a,b>0\) and \(c_k=ab/(a+k\log2)>0\) for every finite nonnegative integer \(k\). The zero-cap case is separated before logarithms are used: the free state is the independent fair-sign product state and its quadratic norm constant is one. No infinite-strength endpoint is admitted.

**Disposition:** KR1–KR2, the finite/countable definition, deletion closure, zero edges, isolated vertices and parameter domains are correct.

## 3. High-temperature path bound and path count: KR6–KR7

For the finite zero-field block, expanding
\[
e^{J_es_us_v}=\cosh(J_e)(1+t_es_us_v)
\]
and summing the free spins gives exactly the odd-boundary numerator and even-boundary denominator in KR6. Both the common spin-count factor and all \(\cosh J_e\) factors cancel in the original normalized expectation. The denominator is positive because it contains the empty edge set with weight one. The notation is explicitly for subsets of edges with parity boundary, not integer-valued currents.

For every numerator edge set, its two odd vertices lie in the same edge component: each component has an even number of odd vertices. There is a simple marked path in that component. After choosing one such path deterministically, remove its edges. The remainder has even degree at every vertex and is disjoint from the removed path. The original subset is recovered from that path and its remainder, so the map is injective and its weight factors exactly.

For each fixed path, its allowed disjoint even remainders form a subset of all the denominator's even subsets. Nonnegative weights permit enlarging that remainder sum to the whole denominator. Summing over paths and dividing by the positive denominator proves KR6. No cancellation, independence of paths or bound on the denominator by one in the wrong direction is used.

Next fix one marked path \(P\). The map \(\gamma\mapsto\gamma\mathbin\triangle P\) is injective into the block's even edge subsets. The spanning-tree argument from Section 2 bounds their number by \(2^{r(B)}\). Every simple marked path has length at least the positive-graph distance, and \(t_e\le\tau<1\), hence
\[
G_B(u,v)\le\sum_\gamma\prod_{e\in\gamma}t_e
\le2^{r(B)}\tau^{d_B(u,v)}
\le2^k\tau^{d_B(u,v)}.
\]
This verifies both statements in KR7. The argument uses no homogeneity, no bound on a block's number of vertices and no executed configuration enumeration. Bridges have one path and rank zero. Disconnected marks have zero free correlation and are treated outside the connected-block calculation; coincident marks have correlation one.

**Disposition:** KR6–KR7 and their normalization, parity, injectivity and support claims pass.

## 4. Finite energy and removal of the prefactor: KR8–KR9

For distinct \(u,v\), conditioning \(s_u\) on all other block spins includes \(s_v\) in the conditioning field. Its conditional mean is precisely the stated hyperbolic tangent of the incident interaction sum. There are at most \(2d\) incident lattice edges, each of strength at most \(J_*\). Thus its absolute value is at most \(q=\tanh(2dJ_*)<1\), and multiplication by \(s_v\) followed by expectation gives \(|G_B(u,v)|\le q\). Nonnegativity follows from the expansion or finite GKS.

Write \(K=k\log2\) and \(\ell=d_B(u,v)\ge1\). The two independent estimates give
\[
G_B(u,v)\le \min\{e^{-a},e^{K-b\ell}\}.
\]
For \(\ell\le(a+K)/b\), \(a\ge ab\ell/(a+K)\). For \(\ell\ge(a+K)/b\),
\[
b\ell-K-\frac{ab}{a+K}\ell
=K\left(\frac{b\ell}{a+K}-1\right)\ge0.
\]
These are exactly the two branches needed for \(G_B(u,v)\le e^{-c_k\ell}\), with no multiplicative prefactor. At \(k=0\), \(K=0\), the second difference is zero and \(c_0=b\); there is no division by \(K\) or excluded bridge case.

This step is essential before articulation products: multiplying only the path-count estimates could have accumulated one factor \(2^k\) per traversed block. KR8 has already removed that factor in each individual block. The proof's exponential constant is uniform over block length and number.

**Disposition:** KR8–KR9, the strict finite-energy cap and the stated zero-rank and diagonal handling are correct.

## 5. Exact free articulation factorization: KR10–KR11

For pieces meeting only at \(v\), global zero-field spin flip within each piece makes its restricted partition sum independent of the value of \(s_v\). After the pieces are glued, the other pieces therefore multiply a chosen piece's weight by a constant. Its free marginal is unchanged. The pieces are conditionally independent given \(s_v\), and spin symmetry gives
\[
E(s_x\mid s_v)=s_v G_{T_1}(x,v),\qquad
E(s_y\mid s_v)=s_v G_{T_2}(v,y).
\]
Their product proves KR10 with the original free normalizers. Off-route branches disappear by the same restricted-partition argument, not by changing boundary conditions on the retained blocks.

The finite block/cut-vertex incidence graph is a tree. Distinct blocks can meet only at a cut vertex; an incidence cycle would join them into one larger subgraph with no separating vertex. Connectivity gives the unique route for the marked pair. A simple path cannot leave this route through a cut vertex and return through the same vertex, since it would repeat that vertex. Its internal distances therefore add. Conversely, concatenating shortest internal paths along the route creates a simple path because consecutive blocks meet only at the prescribed route articulation. This proves the exact distance identity in KR11 as well as its exact correlation product.

Endpoints at cut vertices cause no extra factor. Coincident endpoints use the empty product and distance zero. Distinct free components are independent and centered, so their correlation is zero. Multiplying the prefactor-free KR8 estimates proves the finite form of KR3, including the final lattice-distance comparison.

**Disposition:** KR10–KR11, off-route marginal preservation, shortest-distance additivity and the finite KR3 conclusion pass.

## 6. Signed quadratic bound, polynomial cost and countable free state: KR3–KR5, KR12–KR13

The correlations are nonnegative, so replacing \(f_xf_y\) by \(|f_xf_y|\) is a valid upper bound. Applying \(2|f_xf_y|\le f_x^2+f_y^2\) and symmetry gives the row-sum estimate in KR12. Since every retained path has length at least its lattice displacement, each row is bounded by
\[
\sum_{z\in\mathbb Z^d}e^{-c_k|z|_1}
=\left(1+2\sum_{n\ge1}e^{-c_kn}\right)^d
=\left(\frac{1+e^{-c_k}}{1-e^{-c_k}}\right)^d.
\]
This is precisely \(S_d(c_k)=\coth(c_k/2)^d\). The proof does not infer positive-semidefinite ordering merely from an entrywise comparison; the signed-source inequality is obtained by the displayed absolute-value estimate.

The elementary inequality \(e^c-1\ge c\) yields \(S_d(c)\le(1+2/c)^d\). Substituting
\[
\frac1{c_k}=\frac1b+\frac{k\log2}{ab}
\]
gives a positive affine expression before taking its \(d\)-th power. It is bounded by
\[
(k+1)\left(1+\frac2b+\frac{2\log2}{ab}\right).
\]
Thus the exact constant \(L(d,J_*)\) and polynomial exponent \(d\) in KR5 are correct. There is no claim that the constant is optimal.

For a countable graph, every finite induced piece retains the rank condition. For a fixed finite even marked set, adding isolated vertices and then increasing the nonnegative couplings proves free-domain monotonicity by finite GKS. Odd moments remain zero by global symmetry. The limiting finite-dimensional moments are consistent limits of finite probability laws, determine a countable-spin probability state, and are independent of the exhaustion because the finite pieces are cofinal. This is the canonical free state specified by the manuscript.

For fixed \(x,y\), every finite-piece distance is at least the full positive-graph distance; the finite upper bound therefore passes to the free limit even before a connecting path has entered a particular piece. Finite-source quadratic forms pass by their finitely many moments. Applying the resulting bound to differences of finite sources gives exactly KR13. Finite approximations to an arbitrary deterministic \(\ell^2\) source are Cauchy in \(L^2\), which constructs the claimed spin sum. The \(\ell^1\) sum is uniformly absolutely convergent and agrees with that \(L^2\) limit.

No infinite-block factorization, infinite unnormalized partition function or uniqueness of all Gibbs states is assumed. The assertion concerns one canonical free state, not arbitrary plus or wired states. The stated \(J_*=0\) specialization has independent signs and norm constant one.

**Disposition:** The complete finite and countable Theorem 1, its signed and \(\ell^2\) extensions and all constants pass.

## 7. Exact critical Gaussian normalization and the limited SL input: KR14–KR17

The law is the prescribed infinite critical free state of the original cubic nearest-neighbor model. At every fixed real \(R\ge1\), the full Gaussian source is in \(\ell^1\). Its spin sum is bounded and centered, so \(C_R\) is its finite variance. GKS and the diagonal terms give \(C_R\ge N_R>0\). The quantity \(\chi_n\) is a spatial sum of this same infinite-state covariance, not a sequence of isolated-box susceptibilities.

Absolute summability and nonnegative correlations justify the convolution identity KR15. For \(|z|_\infty\le R\), restricting \(x\) to \(|x|_\infty\le R\) gives the two Euclidean-square bounds \(3R^2\) and \(12R^2\). Their product weight is at least \(e^{-15/2}\), with at least \(R^3\) contributing integer sites. Independently,
\[
\sum_{n\in\mathbb Z}e^{-n^2/R^2}
\le1+2\int_0^\infty e^{-t^2/R^2}\,dt
=1+\sqrt\pi R.
\]
Cubing and using \(R\ge1\) verifies the stated bound on \(N_R\). Combining the estimates proves
\[
\Lambda_R\ge
\frac{e^{-15/2}}{(1+\sqrt\pi)^3}\,
\chi_{\lfloor R\rfloor}
\]
for every real \(R\ge1\), including its exact constant and floor convention. The full source is not cut in the definition of \(C_R\); a nonnegative part of its convolution is selected only to obtain a lower bound. These calculations are the credited CB12–15 argument, correctly repeated here.

I checked SL's complete statement and proof, not only SLR's verdict. SL5 states a positive extended limsup of \(\chi_n/n^{3/2}\). In its finite-limsup case, one fixes \(M>L\), fixes the ensuing cutoff, controls the initial finite contribution, and takes \(n\to\infty\) before \(M\downarrow L\). The infinite-limsup case directly satisfies SL5. KR does not assume SL6's extra finite-limsup premise.

A positive extended limsup forces \(\chi_n\) to be unbounded. Its shell increments are nonnegative, so it is nondecreasing and therefore tends to infinity along all integers. Since \(\lfloor R\rfloor\to\infty\) along all real scales, KR16 gives KR17. This does not transfer a subsequential normalized amplitude to every scale. No Hardy absorption, three-halves all-scale rate, regular variation or exponent is used.

The direct primary Duminil-Copin–Panis and MMS contracts are inputs of the fully read SL source. I did not freshly retrieve those primary papers for KR; SLR's stated primary-reading scope remains its reviewer's scope. No additional primary conclusion is needed by the above divergence deduction.

**Disposition:** KR14–KR17 and every original-state, all-real-scale and susceptibility qualification pass.

## 8. Actual native conditional law and the one-half normalization: KR18

For the two independent actual replicas, write \(q_x=(\sigma_x-\sigma'_x)/2\). The full weighted \(q\) sum is \(Q_R=(X_R-X'_R)/2\), and independence and centering give
\[
E Q_R^2=(2C_R)/4=C_R/2.
\]
The needed conditional expectation is supplied by the actual full GS contract. I checked GS LF67–123 and the complete corresponding GSR discussion, particularly GS LF94–105 and GSR LF58–66. The finite replica transformation has doubled internal couplings, the explicit normalized factor \(2^{-|H|}\), and the two original partition factors in the denominator. At zero field its sectors are free and independent.

GS separately pays the infinite conditional law: arbitrary finite \(q\) monomials retain every used membership label, their odd-multiplicity set determines the sign moment, the boundary comparison permits bounded \(D,t\) cylinder tests, the outer limit is taken at a fixed inner window, and typed-blue nonpercolation pays subsequent inner growth. Canonical free even-moment limits and the cylinder identities identify the entire countable conditional \(q\) law. The second-replica flip identifies the complementary sector and conditional independence. Thus the critical conditional state used in KR18 is actually the prescribed free state on the full induced \(D\), including infinite \(D\).

At each fixed \(R\), the Gaussian source tail is deterministic and summable. If \(W_R=\sum_xw_R(x)\) and \(\epsilon_m=\sum_{x\notin B_m}w_R(x)\), the omitted linear sum has absolute value at most \(\epsilon_m\), and its squared-source difference is at most \(2W_R\epsilon_m\). This holds uniformly over all domains. It passes the finite-source conditional identities to the full source, giving \(F_\infty=E(Q_R^2\mid D)\) and its exact ordinary mean \(C_R/2\).

This step is not obtained merely from weak convergence of finite conditional expectations. GS's full construction is the explicit non-elementary source premise, and no uniqueness for arbitrary doubled-coupling domain states is added. The full GS and GSR were read; their typed-blue, query-bridge and primary ancestors were not freshly reread in full here. Their declared source scope is preserved. GS's later magnetic transfer, finite-observation rate and finite-grid conclusions are not KR inputs.

**Disposition:** KR18 has the correct actual law, complete free-state contract, full source and factor one-half.

## 9. Adaptive retained graphs and all-real loss: KR19–KR24

Each realization first specifies the selected vertices, selected nearest-neighbor edges and retained strengths. The graph \(T_R[D]\) is then obtained by deleting the prescribed vertices and edges, so deletion closure retains its block-rank cap. At each realization its kernel is a newly evaluated canonical free kernel. The statement does not claim that conditioning physical spins on the selection event produces that free kernel.

Measurability follows from finite restrictions: edge and vertex indicators are measurable, and each finite free correlation is a finite continuous function of its retained strength parameters, with a strictly positive finite partition denominator. The selected parameters may depend on the entire experiment; their measurability does not require that they be functions of a finite physical-spin cylinder. Finite positive-source variances increase along free graph exhaustion by GKS and by the added nonnegative source terms. Their limit is measurable. The deterministic fixed-\(R\) tail bound in Section 8 identifies this limit with the full-source kernel. Random graph choice creates no new interchange with a critical physical-volume limit.

Theorem 1 applies pathwise at **\(d=3,J_*=2\beta_c\)**, yielding exactly
\[
0\le F_{T_R}(D)
\le S_3(c_{k_R})\sum_{x\in D\cap V(T_R)}w_R(x)^2
\le L_\beta(k_R+1)^3N_R.
\]
This verifies KR20, including its native strength cap and deterministic constant. The theorem permits retained strengths below the cap and zero strengths; it does not require homogeneous retained couplings.

For the comparison with \(F_\infty(D)\), place finite retained and full induced-domain graphs on a common vertex set. Missing retained interactions start at zero, and retained interactions do not exceed \(2\beta_c\). Restoring them increases every free two-point function by finite GKS. Restoring missing source vertices adds nonnegative diagonal and cross terms because the weights are nonnegative. Common free limits and then the deterministic summable-source limit preserve the inequality \(F_{T_R}\le F_\infty\). The signed norm result in Theorem 1 is not being misused as a signed monotonicity statement.

Appending the selector to the original experiment preserves the ordinary \(D\) marginal. Hence KR18 remains available even when selection depends on both physical replicas or other data. Taking expectation of the pathwise ceiling and dividing by the unchanged positive \(C_R\) gives KR21 with its two displayed upper bounds. Independence of the selector and \(D\) is unnecessary.

If \((k_R+1)^3/\Lambda_R\to0\), the retained fraction tends to zero, and the exact equalities
\[
\frac{E(F_\infty-F_{T_R})}{C_R}
=\frac12-\frac{E F_{T_R}}{C_R},\qquad
\frac{E(F_\infty-F_{T_R})}{E F_\infty}
=1-\frac{2E F_{T_R}}{C_R}
\]
prove KR22. For a fixed deterministic rank-bound function, the right side of KR21 is independent of the selection rule, which pays the stated uniformity. Fixed \(k\) is covered by KR17. KR23 is sufficient because \(\Lambda_R\ge c_G\chi_{\lfloor R\rfloor}\); no rate is inserted into it.

The pathwise ceiling remains valid under other input laws, but the exact one-half mean and numerical loss limits use the ordinary unweighted two-replica marginal. Selection followed by reweighting or extra conditioning would require a different expectation identity. Similarly, a selected edge subgraph is not the full induced graph on its vertex set when other induced edges have been deleted. Both distinctions are explicit in the candidate.

For KR24 the isolated free graph uses the original-strength cap \(J_*=\beta_c\), so \(L(3,\beta_c)\), rather than \(L_\beta=L(3,2\beta_c)\), is the correct constant. Its numerator is an isolated free-core variance. It does not bound the original full-lattice marginal restricted to the same vertices.

**Disposition:** KR19–KR24, adaptive selection, measurable random strengths, the positive-source comparison, constants, ordinary-law losses and all-real uniformity pass.

## 10. Random ranks and nonnegative families: KR25–KR27

A measurable finite integer \(K_R\) bounding the realized block ranks can be inserted into the pathwise estimate before taking expectation. This gives KR25 directly. The random rank need not be independent of the graph, disagreement domain or spins. If its cubic expectation is infinite, the upper bound may be uninformative; the statement expressly permits that case. If the expectation is \(o(\Lambda_R)\), the same retained-fraction and ordinary-law loss algebra applies.

For a finite or countable indexed family, multiply the pointwise estimate by each nonnegative measurable coefficient \(a_h\) and sum. Tonelli applies to the nonnegative series and its extended expectation, proving KR26. No deterministic coefficient budget or independence assumption is needed. This deduction would not be valid for arbitrary signed coefficients, which are excluded here.

At every scale where the stated premise \(E\sum_h a_hF_{T_{R,h}}\ge cC_R\) holds, KR26 forces
\[
E\sum_h a_h(K_{R,h}+1)^3\ge(c/L_\beta)\Lambda_R.
\]
If one fixed positive target fraction is maintained as \(R\to\infty\), the right side diverges by KR17, proving KR27. An already infinite cost is consistent with this necessary condition. No existence of such a successful family is asserted, and the condition is not claimed sufficient.

The object being bounded is exactly the nonnegative sum of recomputed retained free variances. Cross-kernels, signed combinations, other observables and the full magnetic/native response are outside this inequality. The conclusion is a cost for that particular certificate, not a general impossibility result about every use of local graph identities.

**Disposition:** KR25–KR27, their moment and coefficient quantifiers, extended expectations and necessary-only interpretation pass.

## 11. Theta examples, comparison with CB and graph-scope exclusions: KR28

For \(m\ge2\) internally vertex-disjoint marked paths with disjoint edge sets, the edge count is \(\sum_j\ell_j\) and the vertex count is \(\sum_j\ell_j-m+2\). Their union is a single biconnected block: removing an internal vertex leaves the other marked paths connecting its two sides, and removing either endpoint leaves all remaining path pieces joined at the other endpoint. Thus its rank is exactly \(m-1\), as in KR28. When \(m=1\), the path decomposes into bridges instead.

In an actual nearest-neighbor lattice embedding, the distinct first edges imply \(m\le2d\). Articulation gluings preserve the component blocks and hence the rank bound \(2d-1\). The application retains the opening nearest-neighbor and degree hypotheses; it does not assert that every abstract one-vertex gluing can be embedded in the cubic lattice regardless of its degree.

The concrete cubic example has the one direct edge and two internally disjoint length-three detours. It has seven edges and six vertices, hence rank two, and the two cycles made using the direct edge share that edge. It is in \(\mathcal C_2\) and is not a cactus. This checks the strict extension to some overlapping-cycle graphs. The countable claim continues to use finite-subgraph rank bounds, not a new infinite-block theorem.

For completeness, the statement that CB retains a sharper cactus constant is consistent with the displayed constants. A finite simple biconnected block of rank one is a cycle; therefore \(\mathcal C_1\) is the finite-subgraph cactus class. Put \(a_{\rm CB}=-\log\tanh(2J_*)\). Since \(a\le a_{\rm CB}\) and
\[
b-a_{\rm CB}=\log\frac{2}{1+\tau^2}<\log2,
\]
the increasing function \(u\mapsto ub/(u+\log2)\) gives \(c_1<a_{\rm CB}\) for \(J_*>0\). CB's correlation exponent and its corresponding lattice norm constant are therefore sharper on that class. KR properly claims a wider graph class, not an improvement of CB's cactus constant.

The manuscript makes no bounded-treewidth, arbitrary bounded-degree or all-two-terminal-graph theorem. The full disagreement graph is not asserted to have bounded block rank. A number or length of blocks growing without bound is allowed because the per-block exponential has no prefactor; rank growth is controlled only through the explicit cost criterion. None of these exclusions is an unresolved defect in the theorem actually stated.

**Disposition:** KR28, the strict non-cactus example, prior-credit comparison and all graph-scope claims pass.

## 12. Coverage, remaining target and final review disposition

| Claim range or unnumbered assertion | Assessment |
| --- | --- |
| Definition and KR1–KR2 | Correct connected-block cycle rank, deletion closure, finite/countable scope and finite-strength constants. |
| KR6–KR7 | Correct original high-temperature quotient, path-removal injection and cycle-space path bound. |
| KR8–KR9 | Correct finite-energy bound and prefactor-free interpolation, including \(k=0\). |
| KR10–KR11 | Correct free articulation marginals, exact factorization and additive original-edge distance. |
| Theorem 1, KR3–KR5 and KR12–KR13 | Correct signed norm, lattice sum, polynomial cost, canonical countable free limit and \(\ell^2\) completion. |
| KR14–KR17 | Correct full original Gaussian source, all-real comparison and divergence-only use of SL. |
| KR18 | Correct full GS native conditional state and ordinary mean \(C_R/2\). |
| KR19–KR24 | Correct measurable adaptive free kernels, native/original caps, positive-source domination and uniform stated loss. |
| KR25–KR27 | Correct random-rank and nonnegative-family costs; no independence or family-existence assertion. |
| KR28 and remaining discussion | Correct theta rank/example, wider graph scope, retained sharper CB constant and explicit exclusions. |
| Formation, source and authorship statements | Exact frozen objects and read scopes; root remains author; historical source votes are not new KR votes. |

The result supplies an upper bound for isolated retained free variances and a necessary growing rank/weight cost for their specified nonnegative families. It supplies no positive macroscopic retained fraction, no upper bound for the full response, no positive non-Gaussian amplitude, no fixed power normalization, no all-real-mesh field limit and no complete OS/conformal conjunction. The original non-Gaussian three-dimensional Ising conformal-limit objective remains **OPEN**.

**Final mathematical disposition: PASS. Required corrections 0; optional corrections 0; blockers 0; unresolved proved-scope obligations 0; repairs supplied 0. This packet contributes exactly one complete independent KR review.** The report, full reading ledger, checkpoint records, initial declaration audit, canonical fetch records and receipt are saved and read back. The final receipt records the exact final input/output bindings; a separate final byte check follows its readback. Metadata verification is not mathematical testing.

Only cycle-rank-native-retention-review/ was written. The candidate, exact sources, prior CN/NPR/peer-intake packets, root/shared repository files, other units and Forum were not modified. Python was invoked only as uv run --no-project for text/file/JSON/line/byte/hash metadata. No mathematical or symbolic program, configuration-enumeration program, parameter scan, simulation, Actions run or received helper was executed. AGENTS2 contents were not read.
