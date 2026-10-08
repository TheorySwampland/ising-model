# Independent review of the Wick increment comparison

Review date: 2026-10-09. Outcome: **PASS for the complete frozen source and its stated scope.** Lacia, acting as the fresh finite_audit reviewer, read the complete actual saved [source](wick-increment-comparison.md), all 305 lines and all 19 numbered equations, and independently reconstructed its proof. No consequential mathematical defect or required source correction was found.

The reviewed source SHA-256 is:

    425f8409e9e8f166d9a1df0725c2dc26f209910cc746d9bf1883a1ca05a2b632

The saved hash was verified before the audit and again before writing this review. The verdict applies to those exact source bytes. The reviewer did not participate in the theorem's development and did not read or contribute to it before the source freeze.

## Accepted input

The audit read the actual [normalized clock comparison](../work/signed-energy-product.md#normalized-clock-comparison) and [two-replica identity](../work/signed-energy-product.md#replica-identity-and-proof-of-the-theorem), including their exact hypotheses. The comparison is explicitly for every integer charge vector, on every finite graph with finite couplings, and uses the normalized clock law with exponent \(2\sum_eJ_e\cos(\theta_u-\theta_v)\). It is not restricted to a two-point character or to charges at distinct vertices.

For nonnegative ordered fields, taking \(\kappa=J^0\) and \(J=J^1\) in that accepted comparison gives \(|F_{J^0}|\le F_{J^1}\). Taking \(\kappa=J=J^0\) gives \(F_{J^0}\ge0\). Thus the precise nonnegativity and monotonicity required by source equation (5) follow. The two positive clock normalizers remain present in the accepted proof; no unnormalized numerator comparison is substituted.

The audit also read the applicable statements of [critical uniqueness and exhaustion](../work/thermodynamic-limit.md#uniqueness-and-exhaustion), including the extension to every deterministic \(|\kappa_e|\le\beta_c\), and the exact finite [allocation and color-domain kernel](../work/homogeneous-physical-color-transport.md#allocation-and-color-domain). The [application boundary of the root-information obstruction](../work/majority-root-quadratic-information-obstruction.md#application-boundary) was checked for the scope qualification concerning random allocations and color laws.

These existing results are accepted inputs, not new results proved by this review. Ordinary finite ferromagnetic GKS supplies nonnegative spin moments and their coupling monotonicity. No general higher-Ursell monotonicity, Gaussian approximation to the spin law, or conditional infinite-volume color specification is used.

## Replica expansion and Fourier filter

Equations (1)–(2) consistently distinguish labeled observation positions from physical sites. Matchings are taken on positions; physical cancellations occur only when the corresponding spin product is evaluated. At orders zero and two, \(W_J=G_J\), including a repeated pair \(x_i=x_j\), so the induction's base \(D_J=0\) is valid.

For (4), the map
\[
z_v=\frac{e^{-i\pi/4}}{\sqrt2}(\sigma_v+i\tau_v)
\]
is a bijection from two Ising signs to the four clock states, and \(2\cos(\theta_u-\theta_v)=\sigma_u\sigma_v+\tau_u\tau_v\). Two independent normalized Ising replicas therefore give exactly the accepted clock law, with the stated factor two.

For a mask \(R\), the product of the \(2m\) phase factors is
\[
e^{-i\pi(m-|R|)/2}.
\]
It equals \(-1\) when \(|R|\equiv m-2\pmod4\). Choosing the \(\tau\) term at the positions \(B\) contributes \(i^{|B|}(-1)^{|B\cap R|}\), while the product of the normalization factors is \(2^{-m}\). Independence of the two replicas gives \(G_J(B)G_J(A\setminus B)\).

Every odd-cardinality labeled product has zero expectation by spin-flip symmetry. Repeated physical sites do not change this parity assertion: deleting two equal spin factors preserves the parity of the number of remaining factors. For even \(|B|\), \(i^{|B|}=(-1)^{|B|/2}\). These observations give (6), with its leading minus sign, exactly. Coincident sites merely add their signed integer charges in the clock character, so the accepted arbitrary-charge comparison still applies.

The residue indicator is
\[
\mathbf1_{\{|R|\equiv m-2\ (4)\}}
=\frac14\sum_{\ell=0}^3i^{\ell(|R|-(m-2))}.
\]
Summing independently over inclusion of each labeled position gives precisely (7). For \(0<|B|<2m\), the \(\ell=0,2\) terms vanish. At \(\ell=1\), the remaining term is
\[
i^{-(m-2)}(1-i)^b(1+i)^{2m-b}
=2^mi^{2-b}
=-2^m(-1)^{b/2},
\]
where \(b=|B|\) is even. The \(\ell=3\) term is its identical real conjugate. Division by four therefore gives the interior coefficient in (8).

The endpoints require their separate treatment. For \(B=\varnothing\), the filter terms are \(2^{2m},-2^m,0,-2^m\), giving \(a_m=2^{2m-2}-2^{m-1}\). For \(B=A\), the sign of each mask is \((-1)^{|R|}=(-1)^m\), giving \((-1)^ma_m\). These endpoint terms are not zero and cannot be replaced by the interior formula.

After multiplying by the signs and factor in (6), every proper nonempty even \(B\) has coefficient \(1/2\). The two endpoint contributions together have coefficient
\[
-2^{1-m}a_m=-(2^{m-1}-1)=-c_m
\]
in front of \(G_J(A)\). This proves (9) with its exact normalization. At \(m=2\), the allowed masks are the empty and full masks, so the sum contains both equal all-plus and all-minus characters. It is \(W_J(A)-G_J(A)\), consistently with \(c_2=1\). Complementary masks are intentionally retained, rather than accidentally double-counted.

Every summand defining \(\mathcal R_J(A)\) is one of the nonnegative normalized characters covered by (5). Consequently the entire remainder \(\mathcal R_J(A)\) is nonnegative and coupling-monotone.

## Matching count and monotone recursion

For (10), fix one perfect matching of the \(2m\) labeled positions. A subset \(B\) compatible with a decomposition into a matching of \(B\) and a matching of \(B^c\) is exactly a union of some of its \(m\) pairs. There are \(2^m-2\) nonempty proper choices. The factor \(1/2\) therefore gives \(c_m=2^{m-1}-1\). Equal physical vertices may make different matching weights numerically equal, but do not change this labeled multiplicity.

The algebra used in (11) is exact:
\[
W(B)W(B^c)-G(B)G(B^c)
=D(B)W(B^c)+G(B)D(B^c).
\]
Subtracting the correlation version (9) from the pairing count (10) produces precisely the displayed positive recursion for \(c_mD_J(A)\). All its proper subsets have strictly smaller even cardinality. Since \(c_m>0\) for \(m\ge2\), induction from orders zero and two is legitimate.

At each induction step, GKS makes \(G_J(B)\) nonnegative and coupling-monotone, including after physical repetitions are reduced modulo two. Each \(W_J(B)\) has the same properties because it is a sum of products of nonnegative monotone pair correlations. The induction hypothesis supplies them for the smaller \(D_J\). Products of these nonnegative monotone quantities are again monotone under the two ordered endpoint fields. Together with the character remainder, this proves \(0\le D_{J^0}(A)\le D_{J^1}(A)\).

Rearranging that comparison gives \(\Delta G(A)\le\Delta W(A)\); GKS separately gives \(\Delta G(A)\ge0\). For the final bound, telescope each matching product. Every increment is nonnegative, and every unchanged factor in a telescoping term is at most its upper-endpoint value. This proves (12). Grouping its sum over matchings by the distinguished unordered pair leaves exactly \(W_{J^1}(A\setminus\{i,j\})\), with coefficient one and no additional factor of \(m\). This completes all parts of (3).

The manuscript correctly identifies \(D_J\) as the Gaussian pairing polynomial minus the raw even moment. Only at fourth order is it the negative of the fourth cumulant. The recursion does not establish or require a sign or monotonicity theorem for a single higher-order cumulant.

## Observed marginal and canonical passage

An arbitrary fixed observed list in the finite graph already has the moments of its actual marginal; no new law is introduced by suppressing unobserved spins. Thus the theorem compares the two normalized endpoint marginals, rather than separate spin laws obtained by conditioning on different roots.

For deterministic finite induced domains \(U\subset V\), extending the smaller free law by isolated fair spins on \(V\setminus U\) makes both models laws on the same finite vertex set. The smaller coupling field keeps the common interactions within \(U\) and sets every other interaction to zero. It is ordered below the larger field. The finite theorem therefore applies to every observed list in \(U\). The accepted folded color kernel has couplings \(2J\) on each induced allocation domain, so this finite application is valid even at \(2\beta_c\): the finite clock input has no critical upper-coupling restriction.

For random allocation-domain pairs, this is a conditional common-domain statement. Averaging retains the relevant domain conditions and expectations of products of conditional propagators and conditional pair increments. It does not turn those products into products of annealed physical correlations, nor eliminate different allocation supports in the full physical observation. The source states this limitation.

For (13), both deterministic fields \(0\le J^0\le J^1\le\beta_c\) satisfy the accepted critically dominated local-limit theorem. Every spin product for a fixed finite list is a bounded local observable, including when labels repeat. Both fields can be restricted to the same free boxes. There are only finitely many subsets, masks, and matchings for that fixed list, so all identities and inequalities pass term by term.

The two-replica character identities also pass: the finite replica marginals are products of the convergent finite spin marginals. No separate clock uniqueness theorem is needed. This argument takes neither a growing-observation limit nor an all-degree limit, does not establish critical domination for the doubled color couplings, and does not construct a conditional infinite-volume color law. Signed physical endpoint fields outside the ordered ferromagnetic class are correctly excluded.

## Walsh bound and actual reference law

In (14), the observation \(D\) is explicitly a set of distinct physical sites. Its Walsh characters form an orthonormal basis under the independent fair-spin law \(P_*\). Their coefficients are
\[
\mathbb E_{P_*}(f_i\chi_B)=\mathbb E_{P_i}\chi_B=G_i(B).
\]
Spin-flip symmetry removes the odd coefficients, and normalization makes the empty coefficient one in both laws.

Parseval gives the exact first line of (15). The moment-increment comparison provides nonnegative ordered bounds before squaring, so each subsequent squared inequality has the correct direction. Finally,
\[
\operatorname{TV}(P_1,P_0)
=\frac12\mathbb E_{P_*}|f_1-f_0|
\le\frac12\|f_1-f_0\|_{L^2(P_*)}.
\]
The coefficient \(1/2\) agrees with the stated TV convention. This is a finite observed-marginal bound, with its complete higher-order pairing sum retained; no dimension-independent estimate solely by squared pair increments has been derived.

Finite couplings give positive probabilities to every full configuration and hence every observed configuration. Substitution of \(dP_i=f_i\,dP_*\) into the divergence definitions gives (16) exactly. In particular, the correlated reference \(P_0\) leaves the denominator \(f_0\) in chi-square and the logarithm \(f_1/f_0\) in Jeffreys divergence. Neither Parseval nor the Wick comparison removes them.

## Disjoint-pair normalization test

For one interaction edge, with \(t=\tanh J\), the spin density relative to two fair signs is \(1+ty\), where \(y\) is the edge product. The root sign remains fair, and \(y\) has probabilities \((1+ty)/2\). Distinct edges in the example are independent. Their cross-edge two-spin correlations vanish, so the squared pair-increment sum is exactly \(n(1/n)^2=1/n\).

For one pair with \(\delta=t_1-t_0\), the Gibbs log-normalizer terms cancel from the sum of the two directed entropies, leaving
\[
J_{\rm pair}=\delta\,[\operatorname{arctanh}t_1-\operatorname{arctanh}t_0].
\]
Multiplication by \(n\), with \(\delta=1/n\), gives the second line of (17), and in fact its asymptotic is \(1/[n(1-t^2)]\). Both directed relative entropies consequently tend to zero, since each is nonnegative and bounded by their sum.

The one-pair chi-square is
\[
\frac{\delta^2}{2}\left(\frac1{1+t}+\frac1{1-t}\right)
=\frac{\delta^2}{1-t^2}.
\]
Independence multiplies the likelihood second moments, giving the third line of (17) and its stated asymptotic. These computations use the actual reference \(P_0\).

Under the fair reference, \(\mathbb E_*[(1+sy)(1+ry)]=1+sr\). This proves the fourth line of (17). With \(a=1+t^2\), its three terms divided by \(a^n\) converge to \(e^{2t/a}\), \(1\), and \(2e^{t/a}\). Their difference is the strictly positive number \((e^{t/a}-1)^2\), because the example takes \(t>0\). Equation (18), including its exponential growth and constant, is therefore correct.

The actual couplings remain below \(\beta_c\) for all sufficiently large \(n\), because \(t\) is fixed strictly between zero and \(\tanh\beta_c\). All other couplings may be zero. Thus the example consists of actual ordered pair-Ising laws and can be placed on disjoint lattice edges; it is not a hyperedge or an abstract moment construction.

Each one-spin conditional odds ratio lies between \(e^{-2\beta_c}\) and \(e^{2\beta_c}\). Nevertheless, setting every disjoint edge product to \(-1\) attains \(\min f_0=(1-t)^n\), proving (19). Uniform one-spin finite energy therefore supplies no dimension-independent positive lower bound for the density relative to \(P_*\).

The example demonstrates that the exact uniform-reference norm can diverge while the actual endpoint entropies and chi-square vanish. It prevents treating that norm as an equivalent detector of the desired correlated-reference information in this regime. It is not a counterexample to a possible entropy estimate for ordered pair-Ising marginals, nor a disproof of every one-sided estimate involving the uniform norm. The source explicitly preserves the remaining correlated-reference likelihood problem.

## Independence and correction history

The finite_audit reviewer did not develop the theorem, propose the residue filter, or examine the source before its frozen hash was supplied. Lacia independently read the complete saved source and reconstructed all (1)–(19), with the accepted inputs and scope checks recorded above.

A newly spawned, nonparticipating wick_scope_review reader separately checked the observed-marginal and critical passage, finite \(2J\) color-domain application, Walsh normalization, and disjoint-pair test, principally (13)–(19). That reader directly inspected the applicable accepted statements and found no issue. This narrower check supplements the complete review; it is not represented as a second full-proof audit.

The lattice-response author, majority-information subagent, Wick-structure development helper, and research lead are development participants as identified by the source. None is credited here as an independent manuscript reviewer. Their reconstructions were not substituted for the fresh audit.

No source correction was requested or made. This review created only this new review file. It did not change the source, an accepted proof, shared navigation, or a commit, and did not run an old verifier or a numerical scan. The verdict remains tied to the frozen source hash recorded above.

## Canonical correspondence and predecessor audit

Audit date: 2026-10-09. Outcome: **PASS for the complete frozen canonical transfer and the exact predecessor-pointer addition.** This supplement preserves the original mathematical review and extends its coverage to the explicitly identified promotion. No mathematical change or additional theorem is being accepted through metadata.

After receiving the three-file freeze, Lacia read the complete actual saved source and canonical file, each 305 lines, and the complete predecessor diff against HEAD. The independently verified frozen hashes are:

| File | SHA-256 |
| --- | --- |
| [Promoted source](wick-increment-comparison.md) | 2183a8e0cfc4ed3a2fe4dd80c31f517929026415c475a29c6c6b221f578cc12e |
| [Canonical theorem](../work/wick-increment-comparison.md) | d68fa6e5c161e733400d4849d8924802ba7ee0a1ebc1ca23d2eb0b72d5fc8574 |
| [Predecessor with scoped pointer](../work/majority-root-quadratic-information-obstruction.md) | f4258ab7cf14771d2b2fa5cb373472ccba1041222d7e77493a58522eaeed6059 |

### Complete source and canonical correspondence

The source differs from the originally reviewed file only in the final provenance paragraph's status and promotion text. Its development attribution is unchanged. Reversing that metadata replacement exactly recovers SHA-256 425f8409e9e8f166d9a1df0725c2dc26f209910cc746d9bf1883a1ca05a2b632. The completed mathematical-review statement accurately refers to the full review above; the canonical backlink resolves to the new work file.

The entire canonical proof body equals the current source body after exactly four relative work-link adjustments. Their final provenance paragraphs differ only in the relative review link and the source/canonical backlink formulation. All 25 displayed mathematical blocks are byte-identical in the reconstructed original source, the promoted source, and the canonical copy. Each has exactly one occurrence of every numbered tag (1)–(19), in order.

This correspondence preserves the finite free zero-field pair-Ising hypotheses, the actual normalized endpoint laws, arbitrary integer clock charges, both Fourier-filter endpoints, labeled matching multiplicities, repeated-label treatment, coefficient-one comparison, and the distinction between a Wick remainder and a higher cumulant. It also preserves the fixed-observation canonical passage, finite doubled-coupling color-domain scope, restriction on averaging conditional products, actual marginal Walsh formulas, correlated-reference denominator, and the disjoint-pair test with its stated limitation.

The full source and canonical provenance still distinguish the lattice-response author, majority-information branch, Wick-structure helper, and research lead as development participants. None has been relabeled as an independent reviewer. Both frozen footers explicitly leave the correspondence and predecessor audit pending; the present supplement supplies that audit without pretending that their frozen bytes already contain a completed-transfer status. Any subsequent status replacement requires its own narrow metadata check.

### Exact predecessor pointer

The complete HEAD comparison for the predecessor contains exactly one new prose paragraph and its blank separator, after the discussion of equation (27). It removes or alters no existing line. Deleting precisely that insertion restores the full HEAD file byte-for-byte, with SHA-256 a6c02fc10e352b15ff4de5e4bef199397077d656c4070ecd4abdac4719a23986. Its numbered equation sequence remains exactly (1)–(27).

The added pointer reports the actual conclusion of the canonical theorem: every even observed correlation increment for ordered zero-field ferromagnetic pair-Ising laws is at most its Gaussian pairing-polynomial increment, with coefficient one and repeated labels allowed. It expressly retains the upper-endpoint pairing factors in the pair-increment bound. These claims agree with canonical equations (2)–(3) and their labeled formulation.

Its remaining sentence accurately preserves the correlated-reference likelihood denominator and excludes a conclusion of complete-plane entropy or absolute continuity. Thus the pointer does not turn the finite higher-moment result into a dimension-independent squared-pair information estimate, apply it directly to unordered signed physical endpoints, or remove the random allocation/color distinction. The predecessor's artificial-law scope, conditional-color boundary, fourth-cumulant calculation, full-graph comparison, and all other proof text are unchanged.

The pointer's relative link resolves to the canonical theorem. All six links in the promoted source and all six in the canonical file also resolve to their actual local files, including each referenced heading fragment. Their accepted-input destinations are unchanged, and the source, canonical file, and review are linked with the correct directory-relative paths.

### Review integrity and audit scope

Before appending, the complete original review was verified as 15,571 bytes with SHA-256 7267bb2dc4c82fa530606c22969280bfa1bd3cb082c0883bc938fb3da0339759. This supplement is append-only and preserves that exact prefix.

The same fresh finite_audit reviewer performed the complete actual source/canonical read and correspondence audit. The nonparticipating wick_scope_review reader separately checked the entire predecessor HEAD diff, preservation of its 27 equations and old text, the new paragraph's claims against the canonical statement, and its relative link. That narrower supporting audit found no issue and is not represented as a second complete canonical correspondence read.

No source correction is required. Only this review supplement was written; the source, canonical theorem, predecessor, shared navigation, and commits were not changed by the reviewer. The unchanged old proofs were compared for preservation rather than rerun, and no old verifier or numerical scan was used.

### Final metadata receipt

Audit date: 2026-10-09. **PASS for the final status update.** The actual final source has SHA-256 d5ed6893cf7e8c947e43b6fa0e9d5a19452b22e19a7bf1024f558b42bf4e9a35, and the actual final canonical file has SHA-256 7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c. Both saved footers were read. Reversing only the sentence reporting completed correspondence and predecessor review exactly recovers the two respective frozen hashes in the audit table above. The wording accurately records the completed audit; no other source or canonical text changed.

This receipt appends to the complete 21,540-byte review prefix with SHA-256 8f1b77f7f3fd0296a797367521ab71c4d87bd223f08571ff21d0b5763658f3c7. The predecessor remains at its audited hash. No unchanged proof was reread or rerun, and no other file was written.
