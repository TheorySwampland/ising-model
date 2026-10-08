# Complete nonauthor review of the subdivision/FK common-mode counterexample

Reviewer: transport_review. Ising 3.3.3, 2026-10-08 UTC. This is one complete independent mathematical review of frozen SF v1, SF1–SF21 and all boundary and limiting prose. I supplied none of the construction or proof before the freeze. foundation_audit developed the subdivision/FK and Curie–Weiss comparison; root contributed the exact subdivision probability and Hubbard expansion on the author side. Neither is counted as the independent reviewer of this manuscript.

**Decision: PASS, with no mandatory mathematical, normalization, asymptotic or scope correction.** The argument constructs genuine finite zero-field pair-Ising models with arbitrarily small positive delta and arbitrarily large Var(m)/delta. Thus no constant uniform over all finite graphs, couplings and nonnegative sources can bound that ratio. The construction changes the graph, permits growing core degree and unbounded subdivision couplings, and puts zero source weight on added vertices. It is not a counterexample for the prescribed fixed-coupling critical cubic model with full Gaussian source, and it does not solve the original non-Gaussian conformal-limit problem.

## 1. Exact objects, reading and actual execution

The review binds the following raw author objects in averaged-transport-application/allocation-fk-counterexample.

| Object | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| subdivision-fk-even-mode-counterexample.md | 18935 / 257 / 0 | eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b | 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a |
| subdivision-fk-even-mode-counterexample.sources.json | 3001 / 40 / 0 | 022375ca02e1617af567b8c0fdc8773017c00e8889c95e8408e2560d452eb30d | bcbaa4def628b654b22fe53a07f6dab2f5704577 |
| check_subdivision_fk.py | 7072 / 179 / 0 | f4fa7dde9a2c94e7695a9984a6da7f022d32f4ed81c5b23903b8fe03844bb824 | dedddc572a4d6fbf4f1c4fbad5f66b85880d7c0f |
| subdivision-fk-exact-checks.json | 1076 / 29 / 0 | 2abcad315d4032f03a0a705bc822f795ddbde8ed90b7ea30b35a69da358726cf | 935cc43576f2f79381b2efca40817a356435ae68 |
| subdivision-fk-even-mode-counterexample.freeze.json | 1648 / 39 / 0 | 6a48d3296a86aab4f67bf532c0955c09894449dec257574885cb1518b7b9122a | 093be9572a6f6b3a5587d9adcba6f61153ddda81 |

I read all five objects in full, including the full mathematical checker and every exact report field. Both source bodies named in the SF ledger were also freshly read in full:

| Adopted source | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| FI main, fk-source-information-sharpening.md | 13120 / 236 | 1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f | 5e7f1f8cc27d64d44dc77b23969946532a8b8308 |
| FI complete review, fk-source-information-sharpening-review.md | 14019 / 201 | d044b938824b186ad78376b0eb38347cd82e3aa15f1faf7034be35b22fea7c3c | cdef0deb5c5877a330ae596b488b8bec46900a46 |

The captured provenance is commit e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23. The review belongs to that unit's msg directory, as recorded by both the SF ledger and the root's captured FI intake manifest. I verified the exact local bytes, not a newly fetched remote ref. The FI review explicitly records the canonical main's status-only update from its mathematical freeze to the main SHA above; I read that statement but did not perform a new historical delta audit.

All four author-frozen objects and both ledger sources match their expected identities. Seven exact objects, including the author freeze, are preserved under this independent review's author-packet directory. The final original/copy checks are recorded separately from mathematical evidence.

After full static inspection, I ran the unchanged checker once in an independent replay directory. It passed. Its entire 1076-byte output JSON equals the frozen author report byte for byte, including the script hash. The report retains its original author_side_only field because the executed evidence was not rewritten; replay-result.json separately identifies this independent execution. There was no independently reimplemented second checker, extra parameter sweep, current truncation, asymptotic numerical test or ancestor-checker run.

This report's general conclusions rest on the analytic reconstruction below. The single finite triangle fixture verifies finite identities and cannot establish the Curie–Weiss or subdivision limits.

## 2. Which variance and which FK law are involved

The base probability law in SF is the product of two original spin replicas, followed by the normalized FI coin kernel. It is not the source-biased output law with density rho. Var(rho), E S_4 and the component moments in SF4–SF20 are all evaluated under that base law. The common allocation variance is likewise under the original spin-product allocation law.

Given q=sigma tau, the first spin has a zero-field Ising law with coupling 2K_e on edges where q agrees, and zero coupling across disagreement edges. The two allocation classes therefore carry independent conditional spin systems. The specified coin probability 1-exp(-4K_e), allowed only when both replicas agree across the edge, is exactly the Edwards–Sokal coin for that conditional coupling.

Consequently, conditional on q and Omega, the first spin is an independent fair sign on each complete FK component. The allocation is constant on that component, so the second spin is its component sign multiplied by the fixed allocation sign. The two replicas are not being declared conditionally independent; their unconditional independence belongs to the original spin-product marginal.

For component source sums W_B,
\[
 E(X^2\mid q,\Omega)=S_2,\qquad
 E(X^4\mid q,\Omega)=3S_2^2-2S_4.
\]
The fourth-moment identity follows by expanding independent fair component signs: each fourth power contributes W_B^4 and each unordered distinct pair contributes 6W_B^2W_{B'}^2. It retains isolated components and every repeated source label.

Taking expectations gives E S_2=V and
\[
 D_4=3V^2-EX^4=2E S_4-3\operatorname{Var}(S_2).
\]
Since rho=S_2/V and delta=D_4/(2V^2), division when D_4>0 gives exactly
\[
 \frac{\operatorname{Var}(\rho)}{\delta}
 =\frac{4E S_4}{3D_4}-\frac23.
\]
The factor two in the definition of delta is retained. This identity is the correct bridge from a fourth component-mass lower bound to the desired variance ratio.

## 3. Exact original-law preservation under subdivision

For each core edge, the replacement path has L edges and pairwise-private internal vertices. Its zero-field bond parameter is t_{e,L}=u_e^{1/L}, where u_e=tanh K_e is in (0,1). Integrating the internal spins of a chain gives an endpoint factor proportional to 1+t_{e,L}^L sigma_i sigma_j. Its effective coupling is exactly K_e.

All factors independent of the endpoint spins cancel from the core probability distribution. Since distinct paths have no shared internal vertices, integrating all of them preserves the entire original core-spin marginal even when the core has cycles. The same argument applies separately to each of the two independent replicas, preserving their joint product marginal.

The source remains on the core and is zero at new vertices. Therefore X,Y,V,D_4 and delta are unchanged for every finite subdivision length. Every actual edge coupling is finite and positive at every finite L. A zero core coupling can be removed before the construction, as the manuscript says; no expression involving log zero or atanh one at finite L is used.

Let c_e=-log u_e. Then
\[
 a_{e,L}=u_e\cosh(c_e/L)^L,\qquad
 v_{e,L}=u_e/a_{e,L}.
\]
The identity a_{e,L}v_{e,L}=u_e is exact. Since L log cosh(c_e/L) tends to zero for fixed e, a_{e,L} tends to u_e and v_{e,L} tends to one. These are fixed finite-core limits; no uniformity in the later growing core is required.

## 4. Reconstruction of the exact subdivision probability, SF8

Conditional on the two core-spin configurations, internal paths are independent across core edges. For one replica on a given path, use its L independent zero-field bond products before imposing the fixed endpoint product. Each bond product has mean t=t_{e,L}. The product of all L bonds has probabilities (1+r u_e)/2 for r=+1 or -1.

The fine allocation is constant along the path exactly when the two replica bond products coincide edge by edge. For one edge the total equality weight is (1+t^2)/2, and its signed weight is t. Therefore the total equality weight on the path is a_{e,L}, while its signed product weight is u_e.

If the endpoint products of the two replicas differ, equality of every bond is impossible. If both products are r, the unconditional weight of bondwise equality with that common product is (a_{e,L}+r u_e)/2. The two endpoint constraints have probability ((1+r u_e)/2)^2. Dividing yields
\[
 P(e\in\Omega_L\mid\sigma_{\rm core},\tau_{\rm core})
 =\frac{2(a_{e,L}+r u_e)}{(1+r u_e)^2}.
\]
This checks both the numerator factor two and the square in the normalization. No product probability is replaced by an independent allocation marginal.

For r=+1 the limit is 4u_e/(1+u_e)^2=1-exp(-4K_e). For r=-1 it is zero. If the two endpoint products differ it is zero at every L. Thus the limiting conditional edge kernel is exactly FI's coin construction under the unchanged original core-spin pair law. Conditional path independence gives the joint convergence of all finitely many core edges, establishing SF9.

The probabilities at L=1 are also consistent: whenever the endpoint products coincide, the one-edge path has constant allocation with probability one. The asymptotic argument does not require excluding that finite endpoint.

## 5. Conditioning on the entire fine allocation and the strong-coupling limit

Given the entire fine allocation, the first replica is the zero-field Ising model with coupling 2J_{e,L} on equal-allocation path edges and no interaction across the other path edges.

If an entire path is open in Omega_L, its conditional effective bond parameter is
\[
 [\tanh(2J_{e,L})]^L
 =\left(\frac{2t_{e,L}}{1+t_{e,L}^2}\right)^L
 =v_{e,L}.
\]
If a path is broken, its remaining pieces contain at most one core endpoint each. After summing internal spins, a piece attached to one endpoint contributes a factor independent of the sign at that endpoint, by zero-field spin-flip symmetry. Pieces with no core endpoint contribute constants. Hence no residual interaction or field connects the two core endpoints of a broken path.

It follows that the conditional core-spin law depends on the full fine allocation only through Omega_L and is exactly the Ising law on Omega_L with effective couplings atanh v_{e,L}. This statement does not forget a q-dependent field: there is no such field. Every open edge already has equal core allocation at its endpoints.

The conditional X^2 and Y^2 expectations coincide. One can see this either by exchanging the two replicas at fixed allocation or by noting that q is constant on each connected component of the conditional core graph and cross-component correlations vanish. Thus SF10 is the actual common-mode conditional expectation, not a proxy:
\[
 m_L=\frac1V E_{\Omega_L,\operatorname{atanh}v_L}X^2.
\]

For a fixed edge subset of the finite core, every surviving effective coupling tends to positive infinity. A nonaligned spin configuration in one connected component has at least one disagreeing edge and is suppressed relative to its aligned configurations. The limiting spins are independent fair signs on the components. Therefore the conditional second moment converges to S_2 of that subset.

There are only finitely many edge subsets, so this convergence is uniform over them. The bound 0<=m_L<=(sum_i w_i)^2/V is uniform in L at this fixed core. Combining it with the finite-state joint convergence in SF9 passes both first and second moments and proves SF11.

This is a change-of-model approximation. On a fixed original core, only m_core=E(rho given q_core) and its forward variance inequality follow. SF11 does not reverse that inequality; instead the growing fine allocation contains additional information in different physical models while retaining the same core-spin marginal.

## 6. Hubbard representation and fixed-beta integrated expansion

For the complete N-vertex core with K_{ij}=beta/N, the pair-interaction energy equals beta M^2/(2N) minus the constant beta/2. Thus the stated Curie–Weiss law is exact.

Appending x conditional on M with mean beta M/N and variance beta/N gives the joint density proportional to
\[
 \exp[-Nx^2/(2\beta)+xM].
\]
Summing the independent spin signs gives the marginal proportional to exp(-Nx^2/(2 beta)) cosh(x)^N. With z=sqrt(N)x, the construction also gives the exact distributional representation
\[
 z=\beta M/\sqrt N+\sqrt\beta\, Z,
\]
where Z is an independent standard Gaussian. Both descriptions are consistent; the latter supplies the exact cumulant transfer.

Fix beta strictly below one before taking N large, and put v=beta/(1-beta). On |z|<=N^{1/12},
\[
 N\log\cosh(z/\sqrt N)
 =z^2/2-z^4/(12N)+O(z^6/N^2).
\]
Here z^4/N is uniformly small. Exponentiating leaves a remainder bounded by N^{-2} times a fixed polynomial in |z|, times the fixed Gaussian exp(-z^2/(2v)). This justifies termwise integration against each polynomial moment needed.

On the complement, log cosh y<=y^2/2 bounds the true integrand by that same Gaussian. Its polynomial tails beyond N^{1/12} are smaller than any inverse power of N, at fixed v. The absolute tail of the displayed polynomial approximant is treated in the same way. Therefore SF13 is a valid integrated O_beta(N^{-2}) expansion. It is not a claimed uniform pointwise expansion on the whole real line or a remainder uniform as beta increases to one.

The unnormalized correction to the Gaussian normalizer is -E_0 z^4/(12N)=-v^2/(4N). Dividing the second- and fourth-moment numerators by this normalizer gives
\[
 Ez^2=v-v^3/N+O_\beta(N^{-2}),\qquad
 Ez^4=3v^2-8v^4/N+O_\beta(N^{-2}).
\]
Indeed the required Gaussian moments are v,3v^2,15v^3,105v^4; the normalizer corrections supply the factors quoted in SF13. Symmetry gives mean zero. Subtracting 3(Ez^2)^2 leaves
\[
 \kappa_4(z)=-2v^4/N+O_\beta(N^{-2}).
\]

The independent Gaussian in SF12 contributes beta to Var(z) and zero to its fourth cumulant. Hence
\[
 V_N=\frac N{\beta^2}(\operatorname{Var}(z)-\beta)
     =\frac N{1-\beta}+O_\beta(1),
\]
\[
 D_{4,N}=-\frac{N^2}{\beta^4}\kappa_4(z)
        =\frac{2N}{(1-\beta)^4}+O_\beta(1).
\]
This verifies SF14, including its coefficient two and powers of 1-beta. For each fixed beta, D_{4,N}>0 eventually and
\[
 \delta_N\sim [N(1-\beta)^2]^{-1}\longrightarrow0.
\]
No uniform near-critical expansion is needed.

## 7. Actual allocation balance and FK domination

Exchangeability and the identity V_N=N+N(N-1)G_{12} give the stated off-diagonal correlation O_beta(N^{-1}). Independence of the two original replicas gives
\[
 E\left(\sum_iq_i\right)^2
 =\sum_{i,j}G_{ij}^2
 =N+N(N-1)G_{12}^2=N+O_\beta(1).
\]
Since n_+-n_-=sum_iq_i, Chebyshev proves both color sizes divided by N converge in probability to one half. This is the true allocation marginal; no independent coloring assumption is made.

Given q, the agreement graph is the disjoint union of its two complete color classes. Each carries the free cluster-weight-two FK law with p_N=1-exp(-4 beta/N). Conditional on every other edge, an FK edge has open probability p_N if its endpoints are already connected and p_N/[p_N+2(1-p_N)] otherwise. The latter equals tanh(2 beta/N)=r_N.

Conditioning on a prefix of revealed edges averages the full conditional probabilities and retains the lower bound r_N. Sequentially using independent uniforms therefore constructs an FK graph containing a graph of independent Bernoulli-r_N edges. The Bernoulli edges are independent because each is defined using its own uniform and the same deterministic threshold r_N; the FK thresholds may depend on earlier reveals. This proves the stochastic domination needed for increasing rooted-component moments.

The lower graph on a color class of size close to N/2 has limiting mean degree beta, not 2 beta. This factor is correct: r_N is asymptotic to 2 beta/N, while the class contains approximately N/2 vertices. It is the essential subcritical parameter in the next step.

## 8. Rooted random-graph lower limit and progeny moments

For an independent-edge complete graph with n r_n tending to b<1, a root exploration stopped after any fixed number of discovered vertices converges to a Poisson-b branching exploration. Before this fixed stopping threshold, fresh-neighbor counts are binomial with n minus a bounded number of excluded vertices and parameter r_n. Additional edges among a fixed explored set have probability tending to zero.

This argument applies to bounded truncations of the total component size. A large fresh count can simply trigger the fixed stopping threshold, so no unproved bound on an untruncated exploration is needed. It gives the truncated-law convergence used in SF17. Then
\[
 \liminf E|\mathcal C_o|^3
 \ge E\min\{\mathcal T_b^3,H\}
\]
for each fixed truncation H, and monotone convergence as H increases gives SF17. Uniform integrability is neither required nor asserted.

The Poisson-b total progeny recursion gives, with a=E T, d=E T^2 and e=E T^3,
\[
 a=1+ba,\qquad
 (1-b)d=a^2,\qquad
 (1-b)e=a^3+3bad.
\]
The last identity is the compound-Poisson third-moment expansion. These imply
\[
 a=(1-b)^{-1},\quad d=(1-b)^{-3},\quad
 e=(1+2b)(1-b)^{-5}.
\]
Finiteness can be justified directly without an unproved differentiability interchange: apply the recursion to the total progeny through a finite generation. Its first moments are bounded by a; then its second moments are bounded by the fixed solution d; then its third moments are bounded by e. Monotone convergence passes the recursions and gives the displayed exact values. This verifies SF18 at every fixed b<1.

On the high-probability balance event, each color class contains at least n_0=floor((1/2-eta)N) vertices. For each root, keep a subset of n_0 vertices in its own class containing that root. Monotonicity in vertices and FK edge domination bound its conditional third component-size moment below by the one in G(n_0,r_N). The choice of subset is only a lower-bound comparison after q is fixed; it does not reweight the allocation.

Since S_4=sum_i |C_i|^3, summing over all N roots gives
\[
 E S_4/N
 \ge P(\text{balance event})\,
        E_{G(n_0,r_N)}|C_o|^3.
\]
The event probability tends to one, and n_0r_N tends to beta(1-2eta)<1. Applying the lower limit and then letting eta decrease to zero yields
\[
 \liminf_{N\to\infty}E S_4/N
 \ge\frac{1+2\beta}{(1-\beta)^5}.
\]
Both color classes and every core vertex have been counted. There is no factor one half missing in SF19, and no replacement of the original V_N by a color-class variance.

## 9. Ratio divergence and the order of choices

Combining the exact SF4 identity with D_{4,N}/N tending to 2/(1-beta)^4 and the lower limit above gives
\[
 \liminf\frac{\operatorname{Var}(\rho_N)}{\delta_N}
 \ge\frac23\frac{1+2\beta}{1-\beta}-\frac23
 =\frac{2\beta}{1-\beta}.
\]
The argument uses only a lower bound on E S_4, not an asymptotic equality for FK component sizes.

For any proposed finite nonnegative comparison constant K and any positive epsilon, first fix beta<1 sufficiently close to one that this lower bound exceeds 4K. For that fixed beta, choose finite N large enough that delta_N is positive and below epsilon and the finer variance exceeds 2K delta_N. Finally hold this finite core fixed and choose finite L using SF11 so that its actual common-mode variance exceeds K delta_N.

The strict margins justify the final approximation. For K=0 the positive limiting ratio also supplies a positive finer variance and hence a finite L with positive common-mode variance. A negative proposed upper-bound constant is already excluded by nonnegative variance and positive delta.

The subdivision leaves delta_N unchanged exactly, so this is a counterexample in an actual finite pair-Ising model, not merely in a limiting FK experiment. Choosing successively larger K and smaller epsilon gives an actual finite-model sequence with delta tending to zero and Var(m)/delta tending to infinity.

The logical order is fixed beta, then large finite N, then large finite L. Beta may be chosen closer to one only between these completed finite constructions. None of the Hubbard errors, branching estimates or finite-core subdivision bounds was used uniformly over those changing parameters.

## 10. What the counterexample excludes, and what it does not

The theorem excludes a graph-, coupling- and source-independent finite-ferromagnet constant. Its construction uses a complete core of degree N-1, subdivision couplings tending to infinity for each fixed core, and zero source weights at added vertices. Those are explicit features of the model family.

It does not exclude a bound whose constant depends on a degree bound, a coupling bound, Euclidean geometry or the prescribed source class. In particular it is not a fixed-beta_c nearest-neighbor Z^3 model with a positive full Gaussian source. It proves no NS channel statement, actual critical capacity payment, positive continuum fourth amplitude or conformal scaling limit.

The finite FI two-square projection and its absolute ceiling Var(rho)<=1-delta are compatible with SF. A ratio to a quantity tending to zero can become large without violating that ceiling. SF does not claim a positive limiting variance at fixed beta as N grows.

CCC's earlier path obstruction concerned a comparison by A-delta. In the earlier FA task I read the specific CCC path construction and its scope, not the whole general coloring-kernel proof. That bounded prior read supports the distinction used here; it is not upgraded to a new full CCC review. The query-even-mode, tree-threshold and query-bridge source bodies listed only for author deduplication were not newly read for SF by me. Their full-read assertions remain the author's assertions. None supplies a missing step of SF1–SF21, and no repository-wide priority claim is made.

The only adopted finite probabilistic interface needed for the new theorem is the FI original spin/coin construction and conditional signs, both reconstructed above. Its infinite-current completion and summable-source ancestry are not needed for this finite counterexample and are not newly certified by reading FI's existing review.

## 11. Static checker audit and independent replay

The checker uses exact Fraction high-temperature spin weights product_e(1+t sigma_i sigma_j), normalized over all states. Cosine-hyperbolic constants cancel in these spin probabilities. The fixture is one triangle core, each edge replaced by two edges with t=3/5, giving effective core tanh K=9/25. The source is one on the three original vertices and zero on the three added vertices.

The code checks the complete core spin marginal and its second/fourth moments after subdivision. It then enumerates all 4096 pairs of fine spin configurations, forms every fine allocation and mapped core-open-edge record, and compares its exact joint distribution with the conditional-product formula in SF8. It does not assume that the allocation itself is independent.

For each of the 64 fine allocation atoms, it computes the actual conditional X^2 numerator and compares it with the Ising law on the mapped open core graph at bond parameter v_L=225/289. This directly checks SF10, including loop effects. The use of one conditional square is legitimate because the two replica conditional squares are equal, as shown analytically above.

The separate original-core spin/coin enumeration checks E S_2=V, SF4 and the forward projection m_core=E(rho given q_core). The finite comparison of variances in the report is not offered as a reverse data-processing theorem or as an asymptotic lower bound.

The reported counts match the code: 64 fine spin states, 4096 fine replica pairs, 64 fine allocation atoms, 224 nonzero joint core-spin/open-edge records, 64 core replica pairs and 28 nonzero FI allocation/edge records. The possible SF8 edge probabilities are exactly 0, 1/2 and 257/289 for this fixture. All calculations are rational; no current-series cutoff or numerical critical coupling is used.

My one independent replay in a separate directory passed and reproduced every report byte, including all fractions and the frozen script hash. The fixture tests finite identities only. It cannot prove SF13–SF20, an asymptotic parameter choice, or any actual cubic critical claim. Those statements were checked by the analytic arguments above. No extra numerical check is required to establish the manuscript at its stated scope.

## 12. Final disposition

No required correction remains. The finite source normalization, conditional subdivision law, fixed-core variance limit, fourth-cumulant constants, actual allocation balance, FK domination, branching lower limit and ordered finite parameter choices are all valid.

This review adds one complete nonauthor mathematical judgment on SF v1. It adds one independent execution of the unchanged finite checker, not a second implementation or an additional fixture family, and no ancestor review votes. The author and source freezes remain unchanged. The accepted unrestricted finite-model obstruction leaves the original fixed critical cubic Gaussian problem open.
