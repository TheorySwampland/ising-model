# Complete non-author review of BA and its separately frozen coefficient calibration

Review date: 2026-10-08 UTC. Reviewer: occupied-proof-review, unit Ising 3.3.2. BA and its drivers were prepared by branch_energy_audit at the coordinator's request. The later single-coefficient question was proposed by root and implemented by branch_energy_audit. This reviewer did not contribute those calculations or the connected-activity implementation. The reviewer earlier reviewed SB and PA, and authored TS and FS; consequently the support-at-most-four control theorem is a retained authored input, not a new theorem independently reviewed by its author in this report.

**Verdict: PASS for the exact finite law, recurrence, original prescribed fixtures and the one separately specified coefficient calculation.** The complete BA author manuscript, both complete executable drivers and both full JSON outputs were actually read. Each frozen driver was executed exactly once, unchanged, and its complete output matched the corresponding frozen JSON byte for byte. No extra graph, coupling, source search or coefficient search was run. No necessary mathematical correction was found.

This verdict certifies the finite definitions and the values computed within the declared scope. Every tested value is positive and the single tested coefficient is positive. This is neither evidence sufficient for a general sign theorem nor a critical cubic-lattice second-moment estimate. The BA manuscript was frozen before the additional BC coefficient experiment; their scopes are kept separate below.

## 1. Exact actual objects, provenance and source-reading boundaries

All objects in this table were actually fetched from TheorySwampland/ising-model and independently hashed. Full contents were read, including all 1018 lines of BA output and all 698 lines of BC output. They are immutable objects, not automatically proofs of publication in a tree or ref.

| Object | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| BA raw manuscript | 944eace1dca7f4d15274dbaafe7ef9b1dfd89269 | 11981 / 193 | d92b6bf7c3c05d927b1f95038940153c9bc58aea652c0f63f494437bbf22ce96 |
| BA exact recurrence driver | 635ce5bb8c306603a85f983b0f823e3f77dc18e1 | 7288 / 100 | 6b3d1553dd22f11a32e88009d4c90bbaadfa9cb82314785521d42cdb34ca4fc1 |
| BA full output | d3f07c386849a182b3f7848ebf84ab3c7edf51bb | 26553 / 1018 | 55f12232d2cf71b4291c6cedfc1bc09655fe8f9963948d032582354ef4dbf20f |
| BC one-coefficient driver | ed348520e88b524877859198c817cd6e9835457e | 7549 / 103 | 5e55ef4874314fec85ee7a195b4a541445019ce07320936ba87fb45703e1ab42 |
| BC full output | d4a0817a20bd45d51568c23893340840b8dc05a5 | 11412 / 698 | 3abebf3df56d0827dc8e3ba4cb629a3a448cb6440012c946cea20b12f577ade5 |

All five objects end with LF. BA's historical author-freeze prose calls its companion objects in-memory and identifies their expected blobs. Those paragraphs are a freeze record, not a denial of their subsequent actual preservation. This review uses the actual identities above. No prior PA driver or old numerical receipt was substituted for either current driver.

Two supporting repository texts were freshly fetched. SB, actual blob 858e202d49151814556553d45359d31920710184, has 19282 bytes / 258 LF and SHA-256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09. The present fresh read was its lines 89-179, including SB6-SB12, the exact ordered-root B definition, fresh-complement convention and negative-part budget. This is not a new full review of SB's clock proof. FS, actual blob 29edcb721dd56c7cc49b24813e23b0ddffeda91b, has 7763 bytes / 106 LF and SHA-256 c55904c3001f62c43d2d084a5c2b56a57cfedde247a7fd178bc0a29fddaeeb4a. Its whole text was freshly read to bind the control's support and source conventions. The TS main was not freshly reopened in this task; the stronger support-at-most-three bound is the existing input stated in FS and authored earlier by this reviewer.

The old PA approach is relevant method history but is not a numerical premise for this new run. No fresh primary-paper or full repository-history audit is asserted. The finite high-temperature identities and current component recurrence needed here are reconstructed directly in this review.

## 2. Original double-vacuum law and the nested variance loss

Let H be the fixed finite free zero-field ferromagnetic graph, with finite nonnegative couplings and a fixed nonnegative source f. Deleting vertices always restricts these original coefficients and the original couplings to an induced graph. It does not move, renormalize or retune f. Vertices with zero source weight are still graph vertices and can carry currents.

For each induced domain S, write Z_0(S) for the sourceless integer-current partition function. It equals one on the empty domain. On H[S], use two independent original sourceless currents, and let C_z be the complete positive-support component of z, including an isolated z. Define
\[
 V_f(S)=\sum_{a,b\in S}f_af_bG_S(a,b),\qquad
 \Gamma_z(S)=E_{H[S]}^{00}\!\left[
       (V_f(S)-V_f(S\setminus C_z))^2\right].
\]
The square is inside the expectation. In particular, replacing this expression by the squared mean variance loss would be a different quantity and would invalidate the subsequent formulas.

With \Psi_f(S)=\sum_{z\in S}f_z\Gamma_z(S), BA defines
\[
 B_f(S)=\sum_{w\in S}f_w
   \left(\Psi_f(S)-E_{H[S]}^{00}\Psi_f(S\setminus C_w)\right).
\]
In the inner deterministic function \Psi_f(A), each \Gamma_z(A) uses fresh double-vacuum currents on the actual induced complement A. It does not use a second draw on S. A deleted root contributes zero. These conventions agree exactly with the contracted ordered sums in SB7:
\[
 \sum_{z,w\in S}f_zf_w\!
 \left(\Gamma_z(S)-E_w^{00}\Gamma_z(S\setminus C_w)\right).
\]
Thus BA computes the same fully averaged B, not a single partition integrand and not a source-collision probability.

All variances, rooted losses and contractions vanish on the empty domain. A nonempty graph with identically zero restricted source also has zero such quantities. The component law itself remains meaningful and independent of f. No sign or monotonicity of \Gamma, \Psi or B under deletion is assumed.

## 3. Exact high-temperature and spin-polynomial normalization

The identity
exp(J_e sigma_a sigma_b)=cosh(J_e)(1+t_e sigma_a sigma_b)
and summation over spins imply
Z_0(S)=product_e cosh(J_e) P_empty(S), where P_A is the binary high-temperature sum with boundary A. Inserting the spin product at A gives G_S(a,b)=P_{a triangle b}(S)/P_empty(S). For repeated endpoints the boundary is empty and the ratio is one. Squaring the partition function gives precisely BA3, with one factor (1-t_e^2)^(-1) for each retained edge.

In the homogeneous rational case t=r/s, the integer sum I_A(S) includes a factor r for each selected edge and s for each unselected edge. Therefore P_A=I_A/s^{m(S)}. Since cosh^2 J=s^2/(s^2-r^2), cancellation of s^{2m(S)} yields
\[
 Z_0(S)^2=I_\varnothing(S)^2/(s^2-r^2)^{m(S)},\qquad
 G_S(a,b)=I_{a\triangle b}(S)/I_\varnothing(S).
\]
This checks all factors in BA4. The denominator is positive for the three tested tangents, each strictly between zero and one. They correspond to actual finite positive Ising couplings J=atanh(t), without evaluating atanh numerically.

Expanding product_{ab}(s+r sigma_a sigma_b), a term indexed by an edge subset contributes sigma_{boundary}. Multiplying by sigma_A and summing the 2^{|S|} spin configurations kills every boundary except A. The surviving sum is exactly 2^{|S|}I_A. This proves BA5, including the empty domain and diagonal correlation convention. The two enumerations are algebraically exact and sum different finite objects; neither truncates integer-current magnitudes. The hyperbolic prefactor already incorporates all current counts.

## 4. Connected activity and complete component probabilities

Fix a root z in a nonempty S. Every pair of original vacuum currents has a unique complete component U containing z. Both currents vanish on every crossing edge, so the product weight factors into the connected double-current activity c(U) on H[U] and the unrestricted double-vacuum partition function Z_0(S\setminus U)^2. Conversely any such interior and exterior pair, with zero crossing counts, gives a unique valid full pair having C_z=U. Thus
\[
 Z_0(S)^2=\sum_{\substack{U\subseteq S\\z\in U}}
             c(U)Z_0(S\setminus U)^2.
\]
There is no extra endpoint weight, spin factor, color factor or root count. A singleton component has activity one on the loopless fixture graphs. The zero-current record and disconnected complements are included.

Solving this identity for c(S) gives BA7. Induction on |S| identifies the recurrence with the nonnegative connected activity, since all proper subsets have already been identified and the complete-component identity leaves exactly the connected contribution. This proves positivity as a property of the represented current law, rather than treating a successful numerical subtraction as a proof of positivity. A disconnected induced graph has c(S)=0. The choice of root used to compute the recurrence does not change this activity.

The corresponding probability is
\[
 p_S(U)=c(U)Z_0(S\setminus U)^2/Z_0(S)^2.
\]
For every root z in U, this is P(C_z=U). Without fixing a root, it is the probability that U appears as a complete component in the partition. Hence \sum_{U:z in U}p_S(U)=1, whereas the unrestricted sum over all nonempty U is an expected number of components and is generally not one. The manuscript and code preserve this distinction. A falsely globally normalized p_S would alter both weighted contractions.

Summing p_S(U) over U containing a and b gives the original pair-connection probability, equal to G_S(a,b)^2. The driver checks this for every distinct pair of every induced domain. It separately checks root normalization for every root rather than only the canonical root used by the recurrence. These checks are useful validation of the represented law, but the factorization proof above is what establishes it for general finite domains.

## 5. The two source-weight contractions

Conditioning on the complete root component immediately gives
\[
 \Gamma_z(S)=\sum_{U:z\in U}p_S(U)
      [V_f(S)-V_f(S\setminus U)]^2.
\]
Multiply by f_z and sum all roots. A particular component U is weighted by exactly f(U)=\sum_{z\in U}f_z, giving the second line of BA10. This is the first contraction. No normalizer involving f is introduced.

For the second contraction, the root-w average of a deterministic remaining-domain value is
E_w^{00}\Psi_f(S\setminus C_w)
=\sum_{U:w\in U}p_S(U)\Psi_f(S\setminus U).
After multiplication by f_w and summation over w, it becomes
\sum_U f(U)p_S(U)\Psi_f(S\setminus U).
The initial term is f(S)\Psi_f(S). Their difference is the third line of BA10. The same p_S samples only the outer component; the remaining \Psi value is the independently computed induced-domain quantity. There is no assumption that all domain current draws can be coupled by restricting one full draw.

Since p_S(U) depends on the graph/couplings but not f, V is quadratic in f, each \Gamma is quartic, \Psi is quintic and B is homogeneous of degree six. Squaring a polynomial can create mixed coefficients of either sign when its own coefficients are signed; no coefficientwise sign is inferred here. The exact degree is used only for the separately bounded coefficient calculation below.

For any root w in S, GKS and nonnegative original coefficients imply
V_f(S)-V_f(S\setminus C_w)>=f_w^2
on each component record: the removed diagonal term is present and all other removed or reduced covariance contributions are nonnegative. Squaring gives \Gamma_w>=f_w^4, and therefore S_f=\sum_wf_w^2\Gamma_w>=\sum_w f_w^6. These elementary lower checks do not assert monotonicity of \Gamma across domains.

The retained TS/FS controls concern distinct positive SOURCE LOCATIONS, not the number of vertices in the current graph or the number of distinct sampled physical marks. At support at most three the known bound is B>=S_f; at support four it is B>=(5/8)S_f. Graph vertices with zero f remain, and currents can traverse them. I authored those general support results and therefore review here only their exact use as calibration predicates and the implementation; this is not a new independent certification of their proofs.

## 6. Full driver audit

The source-independent construct routine enumerates every binary edge subset of every induced domain, accumulates its exact boundary and integer I_A weight, and separately enumerates all spins to check BA5 at empty and pair boundaries. It computes Z_0(S)^2 as the exact rational in BA4. In the code the field named Z stores this SQUARED partition function, while c stores connected pair activity; the formulas consistently use that convention.

Masks increase from zero to 2^n-1, so every strict submask is already available. The chosen root bit is the least set bit. The recurrence enumerates all proper nonempty submasks containing it; the omitted empty submask cannot contain the root. The current domain's c is recorded before its complete-component table is assembled. The c(empty)=0 convention is compatible with the recurrence, while Z(empty)=1 is separately preserved. Immutable rational operations ensure that subtracting terms from c does not modify the stored Z value.

The profile routine computes V from diagonal terms and twice each unordered off-diagonal pair, so it includes all ordered source pairs. It precomputes each domain's f-mass, then for every U forms p times the SQUARED difference of already available variances. It adds that term to every root in U and contracts independently with f(U). A separate rooted sum checks \Psi. It then computes B both by the f(U)-contracted formula and by the ordered-root definition, requiring exact equality. The remaining-domain rows contain fresh induced-domain variances, losses and \Psi, precisely as BA2 requires.

Reduced rationals use BigInt numerators and denominators with exact greatest-common-divisor reduction, sign normalization and cross-cancellation. Comparisons use exact cross-products. All preliminary JavaScript-number multiplications of source integers involve only the small specified values (at most eight in BA, two in BC), and hence are exact before conversion to BigInt. No probability comparison uses floating point. The graph bit masks are safe at n=5 and n=8; there is no implicit extrapolation to arbitrary large n in this implementation.

The main fixture list is exactly K5 and the eight-vertex binary cube at three tangents 1/5, 1/2 and 4/5. Each model has all-ones and increasing f_i=i+1 positive sources, plus the single stated four-source control (1,2,3,4,0,...). All induced subdomains are recurrence subproblems, not an additional graph search. A zero source coefficient does not remove that vertex from the graph. No hidden random seed, random sampling, external library, current-count threshold or approximate tolerance occurs.

## 7. Replay, output and independent count reconstruction

Each of the two complete function-body drivers was executed once unchanged using the supplied V8 convention. Serializing the return value with JSON.stringify(result,null,2) and a terminal LF reproduced the exact frozen output in both cases. BA completed in approximately 565 milliseconds and BC in approximately 61 milliseconds in this run; these timings are incidental, not mathematical evidence. The successful replay was recorded at 2026-10-08 06:21:20 UTC.

The BA output contains six graph/coupling models and eighteen full-graph profiles. Its compact integer-floor table in the manuscript was independently checked from each exact rational B/S: K5 gives (3,2), (4,4), (4,4), and cube8 gives (3,2), (7,5), (7,6) for the three tangent values in order. The two displayed K5-at-1/5 B examples match the full output exactly. All full-domain \Gamma arrays, minima and empty negative-certificate lists were read.

The aggregate accounting can also be derived independently. There are 3 times (32+256)=864 induced graph/coupling domains, and three profiles each give 2592 domain/profile evaluations. For n vertices the count of unordered pair checks over all induced subsets is binomial(n,2)2^(n-2); thus 3 times (80+1792)=5616 checks occur both for spin pair identities and current-pair/G-squared identities. The number of roots over all subsets is n2^(n-1), giving 3 times (80+1024)=3312 root normalizations. The 864 empty-boundary spin checks correspond to one per domain.

For K5, either fully positive profile has 30 nonzero restrictions of support at most four, and the four-source control also has 30; this gives 90 per tangent. For cube8, each full positive profile has 8+28+56+70=162 such restrictions, while the control has 256-16=240, giving 564 per tangent. Therefore the recorded known-bound count is 3 times (90+564)=1962. These counts agree exactly with the output. They count labeled domain/profile evaluations, not distinct isomorphism classes or independent new theorems.

No negative activity, B value or known-bound violation occurs in these evaluations. The reported minimum B/S on induced domains is one, attained at the first singleton mask; that is a finite fact for these profiles and is consistent with the one-source identity B=S=f_w^6. It is not a global minimization over all nonnegative sources or all ferromagnetic graphs. No pathwise weighted partition-integrand sign is claimed.

The cube is a finite eight-vertex graph and K5 is a finite complete graph. No tangent in this fixed list is asserted to equal the cubic critical value, no graph sequence or scaling limit is evaluated, and no bound uniform in scale follows. In particular these finite positive values do not bound the actual critical negative-part budget B_f^-/(D_f chi_R^2).

## 8. Separate BC six-difference coefficient calculation

BC was frozen after the BA manuscript. It uses the identical source-independent graph construction and profile evaluation code up to the changed final entry point; I compared that shared prefix exactly. Its only model is K5 with homogeneous t=1/5. The coefficient requested is that of f_0^2 f_1 f_2 f_3 f_4 in the unnormalized degree-six polynomial B(f). No additional graph, tangent, source-optimization family or monomial is requested or searched.

Let e_i be a unit source vector and let Delta_i P(f)=P(f+e_i)-P(f). The six labelled slots (0,0,1,2,3,4) give
\[
 \Delta_0^2\Delta_1\Delta_2\Delta_3\Delta_4 B(0)
 =\sum_{k=0}^2\sum_{A\subseteq\{1,2,3,4\}}
    (-1)^{6-k-|A|}\binom2k\, B(k e_0+\sum_{j\in A}e_j).
\]
The 64 labelled subsets coalesce into 3 times 16=48 distinct source vectors. Choosing one of the two identical slots contributes multiplicity two, so the middle coefficient is correctly weighted by binomial(2,1)=2. The code's signedMultiplicity is exactly this coefficient. The zero vector contributes zero by homogeneity and is inserted without calling the profile routine; the remaining 47 source vectors use the same exact recurrence on all 32 induced domains.

To survive these differences, a monomial of total degree at most six must have exponent at least two in f_0 and at least one in each of the other four variables. Those minimum exponents already sum to six, so the only surviving degree-six monomial is the target. Applied to it, Delta_0^2 f_0^2 at zero equals two and each other first difference equals one. The mixed difference is therefore exactly 2! times the ordinary monomial coefficient. Dividing by two is necessary and correct. This is an ordinary polynomial coefficient, not an ordered six-slot kernel without its permutation factor and not a probability.

The full BC output's 48 terms, their nonnegative source vectors and their alternating integer multiplicities were read. The exact mixed difference is 466939335920/27348692907 and the exact coefficient is 233469667960/27348692907>0. The unchanged driver replay reproduces both values and all individual terms. Its one model's kernel checks are 32 normalizers, 80 spin pairs, 80 root normalizations and 80 current pairs, as expected; they are separate from BA's aggregate totals.

Positivity of B at finitely many nonnegative sources does not imply positivity of all its coefficients. Conversely, a negative coefficient by itself need not make B negative anywhere in the nonnegative orthant because other monomials can dominate. A positive single coefficient gives neither coefficientwise nor valuewise positivity in general. The BC output explicitly preserves both boundaries. This computation supplies no general degree-six cancellation theorem and no critical estimate.

## 9. Final verdict and outstanding scope

The complete-current recurrence is exact for the original double-vacuum law, and both contractions compute the same B as the retained ordered-root definition with fresh complementary current laws. Its Gamma is an expectation of a square. The high-temperature/spin checks, all-root normalization checks and G-squared checks have the factors and counts claimed. The fixed BA rational values and the separate BC coefficient are reproducible and correctly interpreted.

No general B>=0 theorem, arbitrary-domain excessivity of \Psi or monotonicity of \Gamma has been established by these artifacts. The general negative-part criterion relevant to the actual critical collision law remains open. The finite source controls do not approximate a growing smooth critical source uniformly for that purpose, and the finite positive data do not replace that missing estimate.

At this review freeze, the BA/BC author objects remain unchanged. No review blob, repository tree, commit, ref, other unit or Forum entry was written during this BA/BC task. This complete review is frozen in memory for the coordinator. If a canonical main later incorporates provenance updates or a new coefficient section, its full bytes and exact changes must be checked separately; no equivalence to an as-yet unread canonical manuscript is assumed here.

## 10. Final canonical binding and independent review of its added Section 7

This appendix follows the complete canonical and binding reads on 2026-10-08 UTC. The preceding raw review is preserved as an exact 22082-byte /162-LF prefix, ending with its original LF: SHA-256 96dcaa5656709b0d5614da7605048d809a58588245c32d2751d7fdbb03e6626f, computed Git identity 3a1cc05f442b5ebfaae69b982cb9faf6834f3cd6. That prefix was frozen before canonical inspection and was not separately written as a Git object by this reviewer. Its historical statement that a future canonical remained unread is superseded, for the exact objects below only, by this appendix; it has not been silently edited.

| Newly read actual object | Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| Complete BA45 canonical manuscript | ac64871f68be7175003e99e70d4bba62be89429d | 16344 /227 | 873c3481156890b097fd015c142f9ec837d9e330e5398322794512dcf63a18be |
| Complete reversible binding and embedded addendum | e5c7faa06a7a46290a1c7786e8842319f0ee33e7 | 9093 /74 | 996ee296488ddb8c084473deeb20cff6b8e0283335c42852576dfc7b37043ddf |

Both actual contents were fully read, not only their metadata or a diff. I independently recomputed their complete identities and executed the exact forward and inverse binding. Each of the five source phrases occurs exactly once at its replacement step; each corresponding canonical phrase occurs once. Applying those five replacements to the actual BA raw manuscript and then appending the declared addendum reproduces the full canonical bytes. Removing that exact suffix and reversing the five replacements recovers the full 11981-byte /193-LF raw manuscript, with SHA-256 d92b6bf7c3c05d927b1f95038940153c9bc58aea652c0f63f494437bbf22ce96. The map's stored success flags were not substituted for this independent comparison.

The five replacements update roles, navigation, actual artifact identities and preservation history. They now credit root for the component-recursion/calibration direction, retain branch_energy_audit's main authorship and prior SB/PA roles, and identify the separately added coefficient exposition. The 06:13:09 UTC preservation statement is the coordinator's recorded receipt, not a claim that I personally performed that storage; my actual fetches and the unchanged-driver replays described above are the evidence for this review. The canonical still distinguishes immutable object storage from subsequent path publication. The navigation targets identify the planned main, review, two drivers, two outputs and batch45 source index; this review does not assert that a commit or ref has already published them.

The new suffix is exactly 3551 bytes /34 LF, SHA-256 8bc3ff37784d8ef63d372ebbe3c2bf842d4b5694acad6f3561961667ab3c08e7. Its computed Git identity is 9255df186b7f0259a30a918463296f5b27477ad7; it is embedded in the actual binding, and no separately stored addendum object is asserted. This is not a prose-only canonical revision. The raw manuscript's thirteen displayed blocks remain byte-identical and in order, and its ten BA1--BA10 tags remain unchanged. The complete canonical has fifteen displays and twelve tags: the only additions are the two displays BC1 and BC2 inside this explicit new Section 7.

I independently read and reconstructed the exact added mathematical text. For a fixed finite graph, couplings and induced domain, the probabilities p_S(U) and all correlations are independent of the numerical source coefficients. BA10 therefore makes V quadratic, Gamma quartic, Psi quintic and B homogeneous of degree six, without requiring any sign for B or its coefficients. For the specified K5 model at t=1/5, the differences Delta_0 twice and Delta_1,...,Delta_4 once annihilate a monomial missing any of the required powers. Every surviving monomial must have exponents at least (2,1,1,1,1); homogeneity of degree six forces equality. The surviving monomial contributes precisely 2! times its ordinary coefficient. Thus the last equality in BC1 is exact. There is no finite-difference approximation, source-law change, repeated-label deletion or limiting argument.

The signed sum in BC1 has the correct multiplicities and signs: the six labelled slots give 64 binary selections; the repeated vertex-0 slots collapse them to 48 distinct vectors with k=0,1,2 and multiplicities 1,2,1. The sign is (-1)^(6-k-|U|). The zero vector contributes zero, and the other 47 vectors are exactly those handled by the unchanged induced-domain profile routine. These source vectors are polynomial evaluation arguments on one fixed actual Ising model. They are not 48 separately normalized collision laws. BC2 agrees with the already fully read and exactly replayed output: the difference 466939335920/27348692907 is twice the ordinary coefficient 233469667960/27348692907, which is positive. The added text preserves the distinction between an ordinary coefficient and an ordered multilinear kernel.

This new section was written after the BA raw freeze, on root's single-coefficient question with branch_energy_audit's implementation. I did not contribute that question, code or explanatory section; the new text's proof is independently checked here. The two frozen drivers and outputs were not modified, and I did not replay them a second time or enlarge the tests during canonical binding. The earlier raw review's Section 8 had already reconstructed the coefficient mechanism and exact output; the present appendix additionally checks the precise new canonical exposition and its provenance against those actual artifacts. My TS/FS authorship and limited fresh source-reading scope remain as disclosed in the raw review and are not upgraded by this binding.

Final verdict: PASS for the complete canonical BA1--BA10 proof and stated bounded computations, including the separately added and independently reconstructed BC1--BC2 exposition. No necessary mathematical correction was found. The positive one-coefficient result proves neither general coefficientwise positivity nor positivity on all nonnegative sources; a hypothetical negative coefficient alone would likewise not prove a negative nonnegative-source value. No general averaged-B sign, arbitrary-domain Gamma monotonicity, critical remainder bound, positive Binder amplitude or solution of the original non-Gaussian conformal-limit problem follows. At this final freeze this reviewer has performed no remote write in the BA/BC task; the complete final review remains an in-memory artifact pending a separate, exact storage authorization.
