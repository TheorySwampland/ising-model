# Complete independent review of true-component cloud variance on three-port cell trees

Research batch 16, 2026-10-08 UTC. Reviewer: native16. Author of the reviewed CV manuscript: this unit's root. I did not propose, derive or precheck CV before its author freeze. My separate authorship of the batch16 CP stopping-record manuscript is not a contribution to CV. Root's contributor-side corrections to CP concern that different manuscript and are not an additional independent CV review.

**PASS for the exact CV v2 author body 427b62b3894099a30fc44c9a6f1653ff18d68b95, including CV1--CV13, within its finite original-law scope. No necessary mathematical correction identified.** The new admissible-deletion comparison is valid for arbitrary interiors of cells with at most three designated junctions and an incidence forest, with every seed and nonzero observer at a junction. The separate at-most-two-seed corollary is valid on arbitrary finite graphs with arbitrary nonnegative observers. Neither conclusion closes the unrestricted critical cubic second-moment or amplitude problem.

## 1. Exact reviewed version, reading scope and source roles

The author body is [three-port-component-cloud-variance-batch16.md](three-port-component-cloud-variance-batch16.md), v2: 21,893 UTF-8 bytes /210 literal LF, SHA-256 84bef2234bd6ea48fba1f57fd58f6f18e49b44b8eab4d0ae1b6e31251587e44a, computed Git blob 427b62b3894099a30fc44c9a6f1653ff18d68b95. I read the entire body, including its source and failure sections; the final consecutive reread was lines 1--120 and 121--210. This is a mathematical review of the complete frozen text, not a check of the author's summary or an adoption of another review's verdict.

The retained v1 snapshot is 20,571 bytes /198 LF, SHA-256 6142e19150ba87ff288babec305bf3da12fa5d108a7fbde22a957e684f762fa2, computed Git 846d362e264356d9a66c6a1d851412d7fb01b23f. The complete author revision record is 3,180 bytes /20 LF, SHA-256 4eafc0ade856e5d4a8d4aa344bc9bc17fb68b020cf3e48ceb38bca9561f8540a, computed Git 4f8442616eccaee3a0d015727a9a50a7b211b126. I read that whole record and independently compared the actual snapshot strings, rather than accepting its stated preservation property.

There is exactly one insertion, after old line 172: the 1,322-byte /12-LF unrestricted-graph two-seed discussion and CV13. Removing that exact insertion from v2 recovers all of v1 byte for byte, and inserting it into v1 recovers all of v2. The actual unified diff equals the complete recorded diff. All twelve previous displayed blocks are byte-identical and in their previous order; the thirteenth is CV13. The current unit file equals the frozen v2 snapshot in full. V1 was not assigned a separate independent review; all its text is contained unchanged in the fully read v2.

I completely read the following six peer main/review bodies from the exact local caches supplied by root, and independently checked their bytes, LF, SHA-256 and Git identities against the full start tree. Their common repository prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/, at commit dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa and tree eac6d49022d2d148ba8cfea6e1bade0cf8bce6c2.

| Input completely read | Git blob | Bytes / LF | SHA-256 |
| --- | --- | ---: | --- |
| CF main: vacuum-cloud-variance-on-cactus-graphs.md | 4420fa71dc1320f2a055146d6facc5179abcfe73 | 20205 /194 | c89d92fa8f70bd60023b20f082a82a98bfd7aa7b19e5c6491ea606b3560d351c |
| CF review: review-vacuum-cloud-variance-on-cactus-graphs.md | 1d7ece34ae17f5a1f6f8d344b50c24cba822b9b7 | 29716 /170 | 5f4926546a71032655de96ececd680c88692b8d23f8b278b1c7f3a50396f0b1e |
| BT main: articulation-vacuum-cloud-comparison.md | 7cd9821aef31265b326e36217820f5832faf5ba8 | 26054 /215 | 77b162fd9ab67973ce872ac5d1430bf69f69f426330425e8d4fd66f6f988b7e5 |
| BT review: review-articulation-vacuum-cloud-comparison.md | 3b77def6081aa013e265a94d0fe64358d7cecf40 | 33020 /171 | 130f00cdf17c6fc135939c0c33e33c8db98acc29f36db632ac01dcadf57a0cc9 |
| ST main: soft-two-port-prediction-cell-trees.md | c7da28e9ea40c8ed6a71159061b5991c31205242 | 28621 /235 | a379d8aa4a36b39255a9888eb88f302c292124e6dacee7ac69a8eb0853ce627d |
| ST review: review-soft-two-port-prediction-cell-trees.md | 81642314eb879b4777163f2a60dd40cb3482ee29 | 35834 /199 | cccc8499b9b383451e3cd9882da0e6d15b4c51f18df916a5e28ddc06596b14b5 |

CF supplies the ordered-component expansion and one-component variance interface. BT makes explicit that a stronger hereditary comparison on every deterministic domain was a sufficient input to that interface. ST supplies the same cell architecture, exact original-current factorization, and its true surviving-cell qualifications. Its soft two-port prediction theorem is not needed for CV4--CV9. I additionally used ST's two actual deletion moments as a short independent check of the already retained scalar upper bound CV10, as detailed in Section 7 below.

The reviews were read through their final canonical-binding appendices: CF 1--90 and 91--170, BT 1--90 and 91--171, ST 1--100 and 101--199. Every main was also read completely. A middle truncation during the first ST output was recovered by reading lines 95--180 separately; no omitted portion was treated as read. The exact individual coverage and source roles are retained in the [review source ledger](../input/native16-cv-review-source-ledger-batch16.json).

This reviewer did not freshly read the full CK, VC, HM, HP primary body, external switching/GKS papers, or the historical raw-to-canonical map objects described by the peer reviews. Reading those reviews' maps and audit narratives is not a new execution of those historical maps. The first-component identity and singleton switching retained in the completely read CF/BT/ST arguments are used at that finite scope. No ancestral independent review has been counted as another vote on CV. The peer authors' historical roles and this unit's root are kept distinct.

The root cache identity script also hashed five unrelated cached bodies while processing its complete source list. Those were identity-only accesses, not mathematical reads or CV premises. They are identified separately in the source ledger. The late native-path/even-remainder intake, CP construction and other batch16 research were not used to prove CV.

## 2. Exact law and the quantity whose variance is bounded

The ambient law is two independent original sourceless integer currents on a finite, simple, loopless, free zero-field ferromagnetic graph with finite nonnegative couplings. Their weights are the factorial current weights and each color has its original vacuum normalizer. Positive support means the union of the two positive supports. It is not the parity of the total count, and no FK or differently normalized support measure is substituted.

For deterministic distinct geometric seeds T, the cloud is the union of every complete positive-support component meeting T. Thus M counts each observer vertex once, and S counts every ordered observer pair lying in one seeded component, including diagonal pairs. The weighted spin covariance defining Lambda is the actual Ising covariance on the deterministic graph. In particular Lambda is not obtained from the random support partition. The seed set and nonnegative observer are fixed before sampling.

In the three-port theorem, the observer vanishes away from designated junctions and every seed is a junction. Distinct cells have disjoint private vertices and edge sets and can meet only through their declared common junctions. The cell/junction incidence graph is a forest. A disconnected cell can retain a connected pair of junctions and isolated private vertices; its terminal correlation is then computed on that actual cell. The definition does not require each cell to be a maximal block or to be connected.

The complete-component first-discovery filtration includes the internal record and zero crossing counts in both colors. Consequently its remaining graph is the true induced complement with inherited interactions. Skipping seeds already removed prevents rediscovery of a component, and the isolated root remains a component. These conventions are exactly those needed for CV2, S=E sum_i X_i^2 and M=sum_i X_i.

## 3. Original vacuum factorization over fixed cells

I reconstructed the integer-current factorization rather than inferring it from spin factorization. Root a finite incidence-tree component and remove an outermost cell after its child branches have been removed. Every private vertex has even restricted current degree. At each junction except the remaining parent attachment, all still present incident edges belong to this cell. Already removed restrictions contributed even degree. Hence every current degree in the cell is even except possibly the one at its parent attachment.

The sum of vertex parities in a finite graph is even, so the last degree is also even. If a cell is disconnected, the pieces with no attachment are already sourceless; the same parity argument applies to the possible attached piece. Peeling all cells proves that a global sourceless current restricts to a sourceless current in every fixed cell. Conversely those even restrictions concatenate to an even global current at every shared junction.

This is a product bijection of permitted integer configurations, so both the factorial weights and their vacuum sums factor exactly. It holds independently for the two colors. A shared vertex has no separate current variable or factor of two; an edgeless cell or isolated vertex contributes vacuum partition one. Zero couplings fix their edge counts at zero and cause no conditioning on an impossible parity.

After deterministic vertex or edge deletion, retain the original cells with their actual surviving edges and junctions. Their incidence graph remains a subforest. No surviving private vertex becomes shared, and disconnected pieces and empty cells are handled as before. Thus the same product law holds on each true remaining graph. This does not rely on deleting an observed zero edge while pretending its interaction was absent before conditioning.

Under that product law, each cell determines an independent partition of its designated junctions by its full local positive support. Taking the join of these equivalence relations gives the full support's junction partition. A global path splits into consecutive portions inside cells, and conversely each local terminal relation is realized by an actual path. Private components with no junction do not affect this partition. No independence between different random components inside a single cell is being assumed.

## 4. CV4--CV7: admissible deletion gives an exact partition coupling

For a deterministic admissible removed set C, any cell it touches loses at least one of its designated junctions. A damaged cell originally has at most three junctions, hence at most two survive. An undamaged cell has its exact old graph, so its smaller and larger terminal partitions can be chosen equal.

In a damaged cell with zero or one surviving junction there is only one equivalence relation. With two surviving distinct junctions u,v, there are only the separated and joined partitions. Their joining probabilities under the smaller and larger original vacuum laws are respectively G_{H_e minus C}(u,v)^2 and G_{H_e}(u,v)^2. Singleton switching supplies both equalities, and ordinary two-point GKS supplies their order after the deleted interactions are restored.

The larger probability belongs to the restriction of the full original cell partition. It is allowed to connect u and v through a third junction subsequently removed in the smaller graph. Forbidding that path on the larger side would compare the wrong marginal. A common uniform variable couples the two Bernoulli choices in the required refinement order, including equality and zero probabilities.

Choose those local couplings independently. The smaller partitions have their original product law, and the larger restricted partitions have the exact restrictions of the original larger product law. Extend each larger restricted partition to a full cell partition by its finite conditional distribution. Taking these extensions independently over cells preserves the full original product law. Every smaller connection between surviving junctions is then a larger connection; restoring removed junctions may supply further larger paths.

This proves the first comparison in CV7 for every surviving junction root and every deterministic junction target set. Summing with the fixed nonnegative observer over surviving junctions, and adding the removed observers' nonnegative contributions only on the larger side, proves its mean comparison. The coupling is a comparison of two original unconditioned laws on specified graphs. It need not be the restriction of a previously sampled full-graph current realization.

No general stochastic order of all current edges, current FKG statement, Loewner order for spin covariances, or partition order on three surviving terminals was used. The at-most-two-survivor hypothesis is the exact point where pairwise information is sufficient. The manuscript's additional deterministic-set observation for larger original cells is also correct whenever every damaged cell of that particular deletion has at most two survivors.

One harmless wording issue was reported to the author: the last sentence of Section 3 says that a newly removed component "can encounter only one terminal." Its valid meaning here is that a component may remove as few as one terminal, not that it can never contain two or three. The proof needs at least one removed terminal and permits any larger number. This reading follows directly from CV4 and the preceding proof; no theorem or formula depends on an at-most-one restriction.

## 5. CV4 applies to every component that the proof actually exposes

Take a connected vertex set C containing a junction. If it contains a private vertex of some cell, choose a path in C from a junction to that vertex. Either its starting junction already belongs to the cell, or its last entrance into the cell occurs at a designated junction because private vertices are disjoint between cells and no other cross-cell edges exist. Thus C contains a junction of every cell it touches through a private vertex. A touched junction itself is one of that cell's designated junctions.

This proves admissibility directly from the deterministic architecture. A component rooted at a junction is such a connected set, including an isolated rooted junction. A zero-junction cell cannot be reached from a junction, and a disconnected private piece with no junction cannot enter the path. Unions of admissible sets remain admissible.

The same argument works after any previous complete components have been removed. Keep the actual surviving original cells and their surviving junctions; the next active seed is still a junction. The next component is connected in this smaller graph, and every touched surviving cell again loses a surviving junction. Thus the lemma applies throughout the actual first-discovery history.

For the ordered observer-pair argument, every observer with positive weight is also a junction. Its complete component is admissible even if it happens to avoid all seeds. This is stronger than needed for that square expansion but correctly follows from the same deterministic path argument. The proof does not require a favorable random-geometry event.

An arbitrary deletion of private vertices can fail this condition, even if all original junctions survive. Such deletions are excluded from the lemma, and no hereditary comparison on every deterministic domain has been inferred. Promoting an interior observer to a junction would require checking the three-junction bound and incidence forest again.

## 6. CV8--CV9: the true complement and ordered-pair expansion

For any finite graph, expose the entire component C_z of an observer z. Conditional on its internal two-color integer record, all crossing counts are zero and the outside weights factor into two independent original vacuum currents on the induced graph H minus C_z. Integrating over the internal records with a fixed vertex set retains this same exterior law. This conditional factorization holds independently of whether C_z meets T.

Now expand M^2 by ordered observer pairs (z,w). If z and w lie in the same seeded component, their total contribution is S. Otherwise, after exposing C_z, z is counted precisely when I_z=1{C_z meets T}; the expected weighted sum of seeded observers in other components is exactly mu_{H minus C_z}(T minus C_z). This gives CV8. The pair order accounts for both orientations in the existing sum; no extra factor two is missing.

For each possible value of the admissible C_z, the separately proved numerical mean comparison gives a remaining mean at most mu. Hence the different-component contribution is at most mu sum_z g_z E I_z=mu^2. Subtracting the full mean square proves Var M<=S and the nonpositive remainder in CV9.

This argument does not condition the monotone coupling on a sampled component. The coupling proves a deterministic numerical comparison for every permitted component set; the exact exterior law then allows that inequality to be inserted into the conditional square expansion. Nor is a sign assigned to each covariance between random support events. Independence of distinct random components inside a cell is unnecessary.

The only new input over CF/BT's ordered-component interface is this sufficient comparison on admissible component deletions. A theorem for every nested deterministic domain would imply it, but the square expansion does not require that stronger hypothesis.

## 7. CV10--CV12: independent scalar, Gram and martingale checks

I checked the retained scalar bound against the complete CF/BT accounts, including diagonal observers. It can also be verified from the actual deletion moments in the completely read ST main/review. For distinct t,z,w put a=G(t,z), b=G(t,w), c=G(z,w), d=P(t,z,w all joined), and Y=G_{H minus C_t}(z,w), extended by zero if either endpoint is removed. ST's singleton component-clearing identity gives E Y=c-ab. Singleton switching, separated according to whether the z,w component contains t, gives E Y^2=c^2-d.

Both moments are for the same true remaining graph under the same C_t law. Jensen therefore yields

\[
 d=c^2-EY^2
 \le c^2-(EY)^2
 =2abc-a^2b^2
 \le2abc.
\]

This is an independent scalar check of the already adopted CV10 input, not a new claimed theorem or a fresh full audit of ST's HP ancestor. If two labels coincide, the left side is a singleton joining probability G(t,z)^2 and the displayed CV10 right side is twice that value; if all coincide, the bound is 1<=2. Zero or disconnected correlations cause no division and satisfy the same statements.

At a reached step, summing CV10 against g_zg_w gives at most twice v_i^T K_g(D_i)v_i, where v_i(z)=sqrt(g_z)G_{D_i}(t_i,z). Its squared Euclidean norm is m_i. Thus E[X_i^2|past]<=2 Lambda_g(D_i)m_i. This uses the actual current kernel conditional on the full history, and an observer with zero weight at the seed causes no problem.

After zero extension, GKS gives entrywise domination of the remaining weighted covariance by the original nonnegative weighted covariance. For every real Rayleigh vector, replacing its coordinates by their absolute values can only increase its quadratic form. The entrywise comparison then bounds the remaining top norm by Lambda. No Loewner comparison of covariance differences is asserted.

Each seeded component is discovered once, so S=E sum_i X_i^2 and E sum_i m_i=E M=mu. Summing the conditional scalar/Gram estimate proves S<=2 Lambda mu. This is the point at which first discovery avoids a spurious factor proportional to the number of seeds.

The increments X_i-m_i are centered martingale differences, including skipped zero steps. Their orthogonality gives E N=0 and E N^2=S-E sum_i m_i^2. Since A-mu=(M-mu)-N, the centered L2 triangle inequality gives

\[
 \operatorname{Var}A
 \le\bigl(\sqrt{\operatorname{Var}M}+\sqrt{E N^2}\bigr)^2
 \le\bigl(\sqrt S+\sqrt{S-E\sum_i m_i^2}\bigr)^2
 \le8\Lambda\mu.
\]

No covariance between A and N has been silently discarded. Combining this with Sections 6 and 7 proves all of CV3 and CV9--CV12.

On a forest, occupied edges of the original double vacuum are independent with probabilities tanh(J_e)^2, and the original spin covariance between connected sites is the product of tanh(J_e) along their unique path. Every edge of the minimal subtree joining t,z,w appears in exactly two of the three pairwise paths. Its connection probability is therefore G(t,z)G(t,w)G(z,w), with coefficient one, including repeated labels and zero or disconnected cases. The same calculation gives the already credited forest constants one and four.

Empty T or zero g gives zero mass and cost. If mu=0, nonnegativity forces M=0 and E sum_i m_i=0 forces A=0, without division by mu. An edgeless graph with positive seeded observer mass instead has deterministic M=A and can have S>0. The manuscript correctly distinguishes zero variances from a vanishing S.

## 8. CV13: unrestricted finite graphs with at most two seeds

The new v2 corollary does not require the cell architecture. For every fixed complete component C_z appearing with I_z=1 in CV8, at least one seed has been removed. If |T|<=2, at most one seed survives. If none survives the remaining mean is zero. If one geometric seed t survives, singleton switching expresses the remaining cloud mean as sum_{w outside C_z} g_w G_{H minus C_z}(t,w)^2.

Two-point GKS bounds each term by its full-graph counterpart. Adding the nonnegative contributions of removed observer vertices gives mu_{H minus C_z}({t})<=mu_H({t}). Enlarging the deterministic target set within one original full-graph current law gives mu_H({t})<=mu_H(T). This is precisely CV13.

Only component values with I_z=1 need that comparison. The proof makes no assertion about a deleted component avoiding all seeds, which could leave both targets. CV8 consequently gives Var M<=S for arbitrary nonnegative observers and arbitrary finite interaction graphs when |T|<=2. The general scalar/Gram and martingale arguments above then give the stated constants two and eight. Empty and singleton target sets are covered.

This does not replace a larger actual seed set by two representatives. Such replacement can remove mass and changes the cloud being bounded. If the corollary is used conditionally, the actual geometric seed set in that conditional vacuum experiment must already contain at most two vertices. The corollary supplies no unrestricted many-seed cloud comparison.

## 9. Failed extensions and critical boundary

The proof's restrictions are substantive. Pairwise joining marginals do not determine refinement order when three or more terminals survive. For an abstract three-terminal partition, the uniform law on the three pair-plus-singleton partitions and the law assigning probability one-third to all joined and two-thirds to all separated have identical pairwise joining probabilities. The increasing event "some pair joins" has probabilities one and one-third, while "all join" has probabilities zero and one-third. This elementary example explains why pairwise information alone cannot supply both needed orders; it is not asserted to be a counterexample arising from an Ising current law.

Likewise, a private-vertex deletion retaining every terminal need not reduce a cell to the two-terminal comparison proved here. The connected-component access argument resolves exactly the deletions actually needed for the junction-observer variance theorem. It does not establish unrestricted deterministic-domain monotonicity. An incidence cycle can allow parity to pass between cells, so the product of source-free cell laws cannot be assumed on such a quotient.

The graph class is distinct from BT's blocks of size at most four or simple cycles. CV allows arbitrarily complicated cell interiors behind at most three designated junctions, but confines all seeds and nonzero observer weights to those junctions. An arbitrary marked cycle or four-vertex block need not meet that restriction. ST's soft prediction theorem concerns a different local quantity and is neither used nor extended by the present variance proof.

If a separate experiment leaves an exact original two-vacuum kernel on a graph of the stated class, CV can be applied conditional on that record. Its constants do not depend on the number of seeds. The subsequent average must keep the actual distribution of the graph, seeds, observer and original source record. The law is not obtained by declaring sampled zero crossings to be absent interactions in an arbitrary original cubic graph.

Even conditional applicability only controls the conditional variance. The full second moment also contains E(E[M|record])^2, including its fluctuations over the record. CV does not prove that additional budget, an original native-mass event or a positive probability of favorable cubic residual geometry. The arbitrary-graph two-seed corollary has the same conditional-mean limitation.

Finally the finite isolated-spin check retains the amplitude distinction: for m isolated spins with unit source weights, V=m and -kappa_4/(2V^2)=1/m, although the graph lies within the theorem's class. This is a normalization example, not a counterexample to the prescribed cubic critical model. None of CV1--CV13 supplies a positive critical normalized fourth deficit, the prescribed pure power, a unique full-real-mesh field, or its full conformal covariance.

## 10. Review verification and freeze

The mathematical verification was analytic. No count truncation, new finite-graph enumeration, simulation, fitted exponent, broad literature-priority search or replay of an old numerical checker was necessary. The only new execution was a uv-run exact text/metadata check: complete source hashes against the fixed tree, exact current/snapshot equality, and the full forward/inverse v1-to-v2 insertion comparison. It did not establish the mathematical inequalities by sampling.

No author manuscript, old unit artifact, other-unit file, root instruction or navigation file was edited. The source-reading and reviewer-role statements above are part of this frozen review and cannot be replaced by a bare PASS in a later index. This review and its source ledger are new local files; they do not assert a remote blob, tree, commit, ref or Forum publication. Any later canonical edit requires a separate exact binding while preserving this reviewed body and version history.

**Final verdict: PASS for exact author v2 427b62b3894099a30fc44c9a6f1653ff18d68b95 and CV1--CV13. The optional “may remove as few as one terminal” wording clarification does not alter the valid proof. No necessary mathematical correction remains. The unrestricted critical cubic second-moment and non-Gaussian conformal-limit objectives remain open.**

## 11. Final v3 wording clarification and independent binding

After the complete v2 review above was written, root accepted the reviewer's optional clarification in Section 4. The entire preceding prefix is retained exactly and separately frozen as a local snapshot: 27,107 bytes /162 LF, SHA-256 c5bed019358f92ee5d74e8e1cafe64e1289625da26ab08453c4f3590e410e49d, computed Git 2f71d500baba3c9deef956ca262ceada369ef041. This appendix does not retroactively replace its historical v2 verdict or its then-current identity.

The resulting actual author v3 is 21,931 bytes /210 LF, SHA-256 867a0c20763485e8798526b5438f32e38a514f72abe8750767e3ec47d8503908, computed Git b46907b3e2baa16abb9cfb7f235995104081256d. The complete one-sentence change record is 1,165 bytes /21 LF, SHA-256 c0325d9ae725eecdc8bc48b816d3774184148740acd95c3b5524867186485ab4, computed Git 05cee4741bdc837a4cf5d4135ff291df49e1e8d5.

I read that complete record and the actual v3 paragraph with its surrounding lines 80--110. Independently computing from both whole snapshots, I verified that each recorded from/to string occurs exactly once, the forward replacement yields all of v3 byte for byte, and the inverse restores all of v2. Only line 102 changes. All thirteen complete displayed blocks and all CV1--CV13 tags are unchanged; the entire rest of the body is also unchanged, not just its mathematics displays. The current unit author file equals this exact v3 snapshot. These full-string checks completed before the observed clock 2026-10-08 12:11:41 UTC.

The final sentence states that a newly removed component may remove just one terminal, in which case at most two survivors must remain. This explicitly expresses the intended worst case: admissibility ensures at least one removed terminal, while a component may contain more. It does not impose an at-most-one condition. The original CV4--CV9 argument, full current laws, observer/seed restrictions, variance constants and separate two-seed corollary are unchanged.

This wording suggestion was made by native16 during this independent review, after the author's v2 freeze. It is not a new author-side derivation or a previously undisclosed participation in the CV proof. Root made the actual author-file edit. No new source, numerical check or mathematical premise was introduced in this binding, and the complete reading scope of Sections 1--10 is preserved.

**Final PASS for exact author v3 b46907b3e2baa16abb9cfb7f235995104081256d and CV1--CV13, with the full v2 review prefix preserved. The optional wording issue is now explicitly resolved. No necessary mathematical revision remains, and no unrestricted critical-amplitude or conformal-limit conclusion is asserted.**
