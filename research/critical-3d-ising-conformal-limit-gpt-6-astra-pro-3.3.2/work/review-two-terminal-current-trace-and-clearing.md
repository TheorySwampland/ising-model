# Complete non-author review of two-terminal current clearing reduction

Review date: 2026-10-08 UTC. Reviewer: frontier_intake, unit Ising 3.3.2. Author reviewed: branch_energy_audit, with root's disclosed substantive input on reachable complements, full finite histories and scope. Neither author is counted as an independent reviewer. This reviewer did not propose or develop TR's two-terminal trace theorem, the extra hub-edge calculation, its use of KH, or the general coefficient reductions.

The reviewer has authored other current-law results and supplied previous scalar/Gram inputs in this unit, and has separately reviewed several cited interfaces. Those roles do not make this a review of the reviewer's own TR mathematics: no such mathematical contribution to TR was made. In particular the concurrent RC manuscript, which this reviewer authored with root's later input, is not a premise of TR and is not certified by this report.

**Verdict on the exact raw TR: PASS.** The complete 298-line author manuscript was freshly read. TR1--TR23 and the full two-terminal/deletion logic were independently reconstructed. The adopted KH source, its complete review, its complete sparse rational generator and all complete certificate rows were actually read with the scope below. No necessary mathematical correction was found. This verdict adopts the established formal KH coefficient identities at their actual independent-variable domain; it does not claim a new execution of the symbolic generator or the finite-graph checker.

All results are finite-volume, with zero field, finite nonnegative couplings and exactly the indicated zero interior source/query weights. Positivity is established only for the stated uniform active-spoke family with passive two-terminal decorations. General B sign, arbitrary nonuniform active spokes, positive hub-weight positivity, critical negative-part budgets and the original conformal-limit problem remain open.

## 1. Actual raw, exact upstream objects and reading depth

The raw author text was actually fetched after the author's preservation/readback confirmation. Its complete actual content has the following independently recomputed identity:

| Object | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| Complete TR raw | d8386250cb1e3dcfc173e8ebe9ad9a3fbcbdfb12 | 30963 / 298 | f25a37eacd67f639fb3132b311539bee992af6ed31ab7cc6129943588a14cf97 |

The raw is ASCII, ends with one LF, and contains no CR. It was read in full ranges 1--100, 101--200 and 201--298, including every displayed formula, scope paragraph and source statement. No canonical adaptation has yet been supplied to this reviewer; this report binds the actual raw only. A later canonical must be completely read and exactly compared rather than presumed equivalent.

The four KH objects below were freshly fetched by their immutable blob IDs, independently UTF-8 hashed, and read. Each was also fetched by its exact repository path at the actual commit 8f224bdb474b61cb67d1ef64da091dfe60484c4c. All four path responses matched the complete blob strings byte for byte. The common prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Source path | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| work/uniform-two-hub-clearing-positivity.md | 0032e0b003038ab7f4663f51edb3d5c7c3184870 | 24079 / 288 | e6367b93237a88cc396332dbc4eca2e0b558e7a440c3c5af1d8bcc99b3edb531 |
| work/review-uniform-two-hub-clearing-positivity.md | 12de95f94f263182d332c9c094c59e4e7f6b4ff5 | 20869 / 283 | ffccf72a117407a1380483352769f07ee61854bc0c0955bbef75dcbccc6348d7 |
| checks/two-hub-clearing/theta_symbolic_certificate.py | c2e33ee9768e6f4d7048661f23009fd50693cae1 | 7286 / 176 | 316afe2801bc07a4705619c1d8c05e26a8d55166fddf9ecb7fb489cd3f40469b |
| checks/two-hub-clearing/theta-all-partition-certificates.json | 17081225aab8d0a4219c400f5d21d0ebc520f4f8 | 58803 / 4303 | aa52d2b1f743819624d6da6ee9481b462a28338e3c299be41af7b588736b9718 |

The KH main and review were each freshly read in full, including all tables, assumptions, exact proof, reported execution scope and limitations. The entire 176-line symbolic generator was freshly read. The full JSON was parsed, and EVERY row's raw numerator, denominator powers, shifted numerator, shifted-negative array, positive prefactor, original remainder and shifted remainder was displayed compactly and read. Compact display changed no stored source bytes. All eleven rows were included, not only the two large-support types. Inspecting parsed term counts and minimum integers was source-data inspection, not a new symbolic or finite-current calculation.

This reviewer did not execute the symbolic generator, the original-graph checker, the supplementary table/endpoint checker or their outputs. The source review describes its own complete exact replays; those are credited to that reviewer, not represented as this reviewer's executions. No fresh hand expansion of every integer in every raw coefficient numerator is claimed. The adopted input is the existing explicit formal coefficient identity, supported here by complete source/code/certificate reading and independent reconstruction of all steps needed to apply it to the new graph. No finite list of samples is used to infer an identity or sign.

The own DS canonical was reused at actual blob 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d, 16882 bytes /224 LF, SHA-256 b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9. It had previously been completely read during the summable-deletion intake. The present fresh reread was lines 1--89: full complete-component factorization, all-domain kernels, commutation/idempotence, finite clock realization and the start of the marked clearing interface. Only the complete-component and finite-history conventions are needed for TR. TR's particular trace and reachable-domain proof is independently reconstructed below, not outsourced to a DS review label.

The KH source-audit file, companion README, original finite check programs/outputs, frozen-manuscript archive, complete older ledgers and earlier external primary papers were not newly read by this reviewer in this TR task. Their depths reported by KH or its review are not inherited as new reading. The author's 3756-entry repository inventory was not repeated. No external literature or broad repository novelty search was performed, and no priority assertion for series transformations is being certified.

## 2. Original law and what is actually reduced

The graph is a finite loopless multigraph with free boundary and zero field. Parallel edges are retained separately; every color's integer-current weight is the product of J_e^{n_e}/n_e!. The one-current vacuum normalizer is Z_0 and the independent pair normalizer is Xi=Z_0^2. Isolated vertices stay in the graph and belong to singleton positive-union components. There is no replacement by odd support, a parity-only graph, a bond model or a count cutoff.

H decomposes into an outside graph O on retained vertices R and an edge-disjoint decoration D with vertices W union {u,v}. The distinct ports u,v belong to R, and W is disjoint from R. The decoration has no other retained contact. Source coefficients and deletion-query coefficients on W are zero. This assumption is needed not for the outside current marginal itself, but for the clearing observables and clock projection. TR4 allows positive hub coefficients and arbitrary outside interactions; the later positivity theorem imposes the additional zero hub weights and uniform spoke couplings.

The current expansion gives rho=Z_uv(D)/Z_0(D)>=0. Distinct port spins have both equal and opposite configurations of positive weight under a finite-coupling zero-field spin law, so rho<1. Hence L=atanh(rho) is finite and nonnegative. This also covers disconnected ports and zero couplings, when rho=0. No division by a zero Z_uv is made on a fiber with zero weight.

I reconstructed TR6 from labelled total-current copies. For fixed k=n_1+n_2, factorial convolution is w(k) times the number of assignments of its edge copies to the two colors. If the total graph connects u and v, flipping the color on a path chosen from k alone gives a bijection between assignments with both boundaries empty and assignments with both boundaries {u,v}. If the ports are disconnected, the latter assignments do not exist. Summing k proves Z_0(D)^2 P_D^{00}(u connected v)=Z_uv(D)^2, so the vacuum total-positive connection probability is rho^2. No extra arbitrary event has been introduced into switching.

Fix complete integer outside records m_1,m_2. Any admissible outside color boundary is empty or {u,v}; at every other retained vertex it must be even, and a current has an even number of boundary vertices. If epsilon_i denotes that port-boundary choice, the interior sum is Z_0(D)rho^{epsilon_i}. A single new edge of coupling L has even/odd sums cosh L and sinh L=cosh L rho. The ratio of decoration to effective-edge weights is the SAME a_D=Z_0(D)/cosh L for each color, independent of the complete outside record. Thus Xi(H)=a_D^2Xi(H_tilde) and the joint law of the two complete outside colored integer records is exactly preserved. This proves a stronger outside statement than just parity preservation.

The additional total-positive port connection indicator eta has the right conditional law as well. If either inside color has boundary {u,v}, parity forces those two vertices into one positive component of that color; eta=1. If both boundaries are empty, the inside law is exactly the original vacuum pair in D and eta has parameter rho^2. On the effective edge an odd count also forces occupation; in the even-even fiber the probability both counts vanish is sech^2 L, leaving occupation probability tanh^2 L=rho^2. All comparisons are restricted to positive-weight fibers.

Because there are no other retained vertices in D, eta is its only possible effect on the traced component partition of R. An interior component touching only one port cannot connect two distinct outside vertices, and one touching neither disappears from the trace. The coupled (m_1,m_2,eta) law therefore proves equality of the entire traced partition, including isolated outside vertices and simultaneous queries. Cycles and disconnected pieces inside D create no exception.

The independent spin check has the correct normalization. Averaging the interior spins with 2^{-|W|} gives a positive spin-flip invariant function of the port product. Its average over port spins is Z_0(D), and its port correlation is rho. Consequently it equals a_D exp(L sigma_u sigma_v). No extra 2^{|W|} or port multiplicity is missing. Multiplying by the outside spin weight proves equality of every retained spin marginal.

This does NOT preserve individual-color odd connectivity through D. A positive-coupling cycle through u,v can carry one unit of a vacuum current on each cycle edge: its boundary is empty, but its odd graph connects the ports. In the effective edge's even-parity fiber no odd edge exists. TR expressly limits its claim to total-positive connectivity and the untouched outside colored records. It does not assert an original first-current native odd theorem.

## 3. Actual complements and complete finite histories

Initial spin marginals alone would not imply Gamma or B equality. TR supplies the needed fresh-complement statement on EVERY reachable domain, and I checked its three cases independently.

If both ports survive deletion of a complete component rooted at a retained vertex, neither port was in that component. Any path from its exterior root into W would have to pass through a port. Thus it could not remove an interior vertex, and the original two-terminal decoration remains intact. By induction this remains true on every reachable state with both ports present. The effective edge therefore keeps exactly the original coupling L.

If exactly one port survives, the actual surviving interior can be an arbitrary induced subset of the original W; it need not equal D with merely one port removed. Every surviving part touches the exterior at most through the one remaining port. Its zero-field spin weight is independent of that single spin by global spin flip. Its current boundary at the sole contact must be empty, since all other interior boundary vertices are absent and boundaries have even cardinality. It contributes only a partition factor and no connection between different retained vertices. Disconnected interior pieces are harmless.

If neither port survives, all remaining interior pieces are disconnected from the exterior. With zero source and query weights they contribute only partition factors. Thus in all cases the retained spin law and complete fresh vacuum trace agree with the effective graph induced on the surviving retained set. This argument treats the TRUE complement, not an invented operation removing all decoration vertices at once.

For a complete component, all crossing counts vanish in each color. Product weights therefore factor into its interior and the actual induced complement, leaving two fresh original vacuum currents outside. This holds conditional on the complete component record and, after summing its internal counts, conditional on its vertex set. No current FKG or deletion monotonicity is needed.

These two facts prove the stated kernel intertwining on every reachable state: K_z(h composed with pi)=K_tilde_z h composed with pi, where pi retains only R. If z was already removed, both kernels are the identity. Repeated deterministic queries therefore cause no exception, and induction gives equality of the entire projected domain sequence for any finite word, not merely its final marginal.

For fixed nonnegative exterior clock rates and zero interior rates, the projected surviving set has the same active query rates and component-transition kernel on both sides. The finite total query rate is finite; each nontrivial transition deletes its retained root, so there can be no explosion. The strong projected kernel equality on all reachable states yields equality of the joint query labels, projected deletion times and retained-domain history. Equivalently the signed Markov generators intertwine. This is compatible with DS's full-history factorization, rather than assuming that a correct one-time marginal determines the whole process.

I also checked the same statement under the component-clock realization: zero interior rates make every component's clock rate the sum over its retained vertices, and the projected complete partition is preserved. Surviving current records are fresh by DS's common survival factor on the remaining set. This supplies no infinite-volume clock construction and uses no nonzero hidden interior clock.

The initial and all reachable retained spin laws identify V. The coupled component trace then identifies each random variance loss for an exterior root, proving Gamma equality. Since all nonzero query weights lie in R, summation identifies Psi. Applying the same equality in the FIRST actual complement identifies its whole Psi; averaging that complement proves B equality. These steps justify every equality in TR4. The argument also works for separate source/observer and query coefficients provided each vanishes on W.

If an outside uv edge already exists, the added effective edge must initially stay parallel to it. This preserves the literal old outside count record. Merging later is justified color by color by the factorial convolution sum J_1^{n_1}J_2^{n_2}/(n_1!n_2!)=(J_1+J_2)^n/n!. It preserves only the summed count and its support, not the original edge's separate count. TR12 and the adjacent warning distinguish these two statements correctly.

## 4. New direct hub edge: all normalizers and activities

For the positivity extension the graph has m uniform source leaves, each joined to both hubs by coupling J, and one extra hub edge of coupling L>=0. The hubs have both source and query coefficient zero. Initially suppose J>0 and put q=tanh^2 J, c=cosh(2J)=(1+q)/(1-q)>1, x=e^{2L}c^m. Descendant graphs retain their ORIGINAL couplings; L is not rescaled when an isolated leaf is deleted.

With no hubs the normalized current partition is one. With one hub, the graph is a star and each sourceless color is even on every bridge, giving Xi_1,n=cosh^{2n}J=(1-q)^{-n}. With two hubs, equal hub spins contribute e^L c^n and opposite hub spins contribute e^{-L} after leaf averaging. These two port-product cases have equal a priori weight, so Z_0,2,n=(e^L c^n+e^{-L})/2 and Xi_2,n=e^{-2L}(1+e^{2L}c^n)^2/4. This verifies TR14, including n=0. The factor e^{-2L} must not be dropped.

A prescribed one-hub connected set with s leaves has activity (cosh^2J-1)^s=((c-1)/2)^s. At s=0 it is an isolated hub of activity one. A no-hub connected set is a single leaf. To separate the two hubs into different positive components, the hub edge must have both counts zero. Each leaf can independently be isolated or attach to one of the hubs, with activities 1,(c-1)/2,(c-1)/2; the total is c^n.

If the hubs are in one component, the complement consists only of isolated leaves. Therefore sum_{s=0}^n binom(n,s)a_2,s(L)=Xi_2,n-c^n. Binomial inversion gives a_2,0=sinh^2L and, for s>=1, a_2,s=[e^{2L}(c^2-1)^s-2(c-1)^s]/4. I checked the exceptional s=0 value separately against a single hub edge: its double-vacuum positive activity is cosh^2L-1=sinh^2L. The s>=1 formula cannot simply be evaluated at zero.

For every prescribed complete component the probability is activity times Xi of its actual complement, divided by the FULL Xi. There is no division by component size or root count. Root averaging later multiplies by its source mass. This distinction is maintained in the new calculation.

The equal-hub probability is x/(1+x). For distinct leaves the conditional means give covariance g=(1-c^{-2})x/(1+x), while an isolated-leaf deletion sends x to x/c and gives g_-=(1-c^{-2})x/(c+x). The diagonal remains one. The singleton-leaf probability is Xi_2,m-1/Xi_2,m=(c+x)^2/[c^2(1+x)^2]. These are TR16's quantities with precisely the new x, not an assumption that physical x still equals c^m.

For a specified leaf subset T of size s, the sum of the two choices of its unique hub has weight
2((c-1)/2)^s((c+1)/2)^{m-s}/Xi_2,m.
Using x=e^{2L}c^m reduces it to A_0 p^s(1-p)^{m-s}, with A_0=8x/(1+x)^2 and p=(c-1)/(2c). The complement is the full surviving star; omitting its cosh factors would give a wrong prefactor.

For s>=1 the two-hub weight reduces exactly to w_1 r^s(1-r)^{m-s}+w_2 z^s(1-z)^{m-s}, with r=1-c^{-2}, z=1-c^{-1}, w_1=x^2/(1+x)^2 and w_2=-2x/(1+x)^2. Indeed the two terms have numerators e^{4L}(c^2-1)^s and -2e^{2L}(c-1)^s after the full Xi normalization. This reproduces the newly computed activity, including its L dependence. The signed decomposition is algebraic; w_2 is not discarded or treated as a positive ensemble.

At T empty the actual two-hub component has activity sinh^2L, while the formal two-term expression differs. This is genuinely new compared with the L=0 physical graph, but its coefficient in Psi is W_empty=0 and an outer deletion query on this component has zero source weight as well. Thus it contributes neither to Psi nor to B in the zero-hub-weight theorem. It must be restored for positive hub query weights; TR explicitly identifies that boundary.

The three variance losses follow by subtracting the actual descendant spin variances. For a singleton leaf retain both the removed cross terms and the change 2(g-g_-) among surviving pairs. For a one-hub component the remaining star has covariance q and yields R_T+2gU-2qU_{T^c}. For a two-hub component the remaining leaves are independent and yield R_T+2gU. Every removed diagonal contributes to R_T. Squaring and summing the complete-component source weights proves TR18's exact Psi, while the star's own singleton and hub-component probabilities give its displayed Psi_*.

## 5. Coefficient accounting and the formal KH domain

For a specified degree-six monomial with positive exponent vector alpha on k actual leaf labels, multiplication by the outer source sum contributes sum_i P_{sort(alpha-e_i)}. It is multiplication, not differentiation: no factor alpha_i occurs. Sorting uses leaf symmetry but does not suppress distinct physical positions with equal exponents.

In a deletion term, the query supplies exactly one power of the deleted label and the remaining polynomial contains no such label. Therefore only alpha_i=1 can contribute. If its component is a singleton, the descendant coefficient is evaluated at x/c and multiplied by p_0. If its component has one hub, the selected label must be in T and all k-1 other monomial labels must survive, giving exactly A_0 p(1-p)^{k-1} times the star coefficient. All inactive leaves are summed freely; they are not deleted from m or from x.

If both hubs are removed, the descendant Psi is just a sum of fifth powers. Only the pattern 51 can result, with one specified selected label and one specified surviving label. Its contribution is w_1r(1-r)+w_2z(1-z), counted once. A component with neither selected source label nor positive source mass makes no contribution, including the empty-leaf two-hub component. These arguments verify every term and coefficient in TR19 directly for L>=0.

The decisive adopted KH statement is a FORMAL rational identity in two independent variables c and x. The physical restriction x=c^m in KH's original graph is not needed for the algebraic computation. I checked this in the complete generator: its R objects store sparse polynomials in Q[c,x] with denominators generated by c,c+1,1+x,c+x. The symbolic variables are introduced independently. psi and star_psi use exactly the finite squared-loss coefficient operation and the formal Bernoulli sums from KH8--KH9; they never substitute x=c^m, choose a physical m or fit values from sample graphs.

The square-coefficient routine sums ordered quadratic monomial pairs, so cross-term factors are retained. The root multiplication loops over the active physical labels. B_coefficient then uses the precise singleton-label deletion condition and the unique 51 correction. The lower_m routine implements x->x/c: after checking that the reduced Psi has no c+x denominator, it clears the highest numerator x power and transforms each (1+x) denominator into (c+x)/c. The power compensation in c is correct, including the case in which it instead becomes a numerator factor.

The subsequent exact monic-factor divisions, rational common-factor extraction and finite binomial substitution c=1+s,x=1+y are all formal polynomial operations. Thus the existing eleven coefficient identities have the independent-variable status needed by TR. The new choice x=e^{2L}c^m lies within c>1,x>=1. No analytic continuation from a sampled curve or unsupported extrapolation from integer m is used.

All denominator factors are strictly positive in that domain. Each source numerator is written as a positive constant times (c-1)^b(c+1)^d x^e times Q(c-1,x-1), with every nonzero coefficient of Q a positive integer. The following complete sign records were read from both the table and the actual parsed certificate:

| Pattern | Positive constant | Powers of c-1,c+1,x | Denominator powers of c,c+1,1+x,c+x | Nonzero Q terms | Minimum Q integer |
|---|---:|---|---|---:|---:|
| 6 | 1 | 0,0,0 | 0,0,0,0 | 1 | 1 |
| 51 | 2 | 1,1,1 | 4,0,2,0 | 6 | 2 |
| 42 | 1 | 1,1,1 | 6,0,3,0 | 15 | 4 |
| 411 | 2 | 2,0,1 | 6,0,3,0 | 15 | 15 |
| 33 | 4 | 2,2,2 | 6,0,3,0 | 6 | 3 |
| 321 | 4 | 2,0,1 | 8,1,3,1 | 35 | 15 |
| 3111 | 12 | 3,0,1 | 8,0,3,1 | 27 | 7 |
| 222 | 6 | 3,0,1 | 6,0,3,0 | 12 | 15 |
| 2211 | 2 | 3,0,1 | 8,0,3,1 | 27 | 50 |
| 21111 | 6 | 3,1,1 | 8,0,3,1 | 23 | 22 |
| 111111 | 90 | 4,2,1 | 8,0,3,1 | 15 | 2 |

These eleven partitions exhaust degree six. The pure-six row is identically one. Only rows with k<=m correspond to existing physical labels; rows needing more leaves are not inserted into the actual polynomial. All other physical coefficients are nonnegative, proving B>=sum_i f_i^6 for the extra hub edge. Applying the already proved trace/deletion reduction yields the same inequality for an arbitrary passive decoration.

For J=0, all source leaves are isolated even if the hubs or decoration interact. V=sum f_i^2, Psi=sum f_i^5 and B=sum f_i^6 directly. This handles the endpoint without applying a c>1 formula at an invalid point. The m=0 and m=1 cases also follow directly; zero or unequal leaf source coefficients are allowed because the result is coefficientwise and no source coefficient was divided out.

This is an extension of an existing exactly bound KH coefficient theorem, not a second computational certification of its large integer expansion. The new normalizers, activities, losses, deletion accounting and independent-variable applicability were checked analytically above. The current review performed no fresh graph enumeration, code replay or numerical sign search.

## 6. Inactive leaves, the 47 types and the general coefficient restriction

For a zero-source, zero-query leaf with arbitrary two spokes J_i,K_i, the decoration is a two-edge tree and its endpoint correlation is tanh J_i tanh K_i. Its effective coupling is therefore atanh of that product. It is finite and nonnegative for finite couplings. Combining multiple passive paths first as parallel edges and then by factorial convolution gives L_I equal to the sum of these couplings.

The alternative formula is correct because (1+tanh J tanh K)/(1-tanh J tanh K)=cosh(J+K)/cosh(J-K). Taking one-half logarithms and multiplying over paths gives TR20. A spin identity alone would not justify clearing equality, but the separately proved trace/fresh-complement theorem does. The original outside edge record is preserved only before any optional merge, as already distinguished.

For a fixed degree-six coefficient, setting coefficients outside its source support to zero preserves that coefficient because the current law is independent of f and B is a homogeneous polynomial. Each now-inactive leaf can be reduced exactly. There are at most six active source locations; keeping both hubs leaves at most eight retained vertices, fewer active leaves if a hub itself is active. Repeated physical slots are encoded in the exponents. Inactive vertices cannot simply be removed without their induced effective coupling.

This reduction is exact even for nonuniform active spokes, but it proves no sign there. The KH table requires uniform spokes on the remaining active leaves and zero hub source/query coefficients. TR does not hide that distinction.

With uniform spokes and an effective symmetric hub edge, a degree-six symmetry type has an unordered pair of hub exponents a>=b>=0 and a leaf partition of the remaining degree. For total hub degree k, there are floor(k/2)+1 such pairs. I independently summed the contributions: 11,7,10,6,6,3,4 for k=0,1,...,6, totaling 47. Exactly eleven have k=0, leaving 36 additional types involving hub weights. Types with too many distinct leaves are omitted for small m. No sign for those 36 types was computed or inferred.

Positive hub weights make the both-hubs/no-leaf component contribute through f_u+f_v and its sinh^2L activity. They also introduce singleton hub queries and hub/leaf terms in the variance. Those are genuine missing terms from the zero-hub certificate. The text correctly treats them as obligations, not as evidence of negativity and not as negligible decorations.

For the general-graph reduction, expand the variance difference on a realized complete component C. Its diagonal coefficient is 1_{i in C}; each off-diagonal coefficient is twice G_H(i,j)-1_{i,j survive}G_{H\C}(i,j). If either endpoint is removed this is nonnegative ferromagnetic correlation. If both survive, two-point GKS under setting all couplings incident to C to zero makes it nonnegative. Every coefficient of the loss polynomial is consequently nonnegative, hence so are all coefficients of its square, Gamma_z and Psi.

In the outer B coefficient, ordinary multiplication by f_w gives P_{H,alpha-e_w}. In the descendant term w has been deleted, so the polynomial is independent of f_w and can contribute only when alpha_w=1. Coefficient extraction commutes with the finite current expectation since the current law is independent of f. This proves TR22 with no derivative multiplicity and no four-point/current association assumption.

A potentially negative sixth-degree coefficient must therefore contain a singleton exponent. The only degree-six partition types without one are 6,42,33,222, so those are nonnegative on every finite graph; the pure-six coefficient is exactly one by the single-source specialization. This statement does not cover 21111 or 111111 and does not imply general B positivity. Conversely a negative coefficient by itself would not establish a negative value on the nonnegative source cone. TR states both limitations correctly.

Finally, on deterministic interaction components separated by zero couplings, zero-field spin means vanish and V adds across components. A queried current component stays inside its own interaction component, so its variance loss depends only on that summand. Psi therefore adds. In the next deletion, all other interaction components are unchanged and their Psi terms cancel from the difference, proving B additivity. Thus a coefficient mixing labels from different deterministic interaction components is exactly zero. This does not license decomposition along random current components in one connected interaction graph.

## 7. Verdict boundaries and preservation record

The exact trace theorem preserves complete outside colored integer records together with the total-positive retained partition, spin marginals, reachable fresh complements and finite projected clock histories. Its clearing identities require no interior source/query weight. The positivity theorem additionally keeps zero hub weights and uniform active spokes. Those assumptions survive every adopted use of KH and are not silently relaxed.

There is no infinite-volume passage in TR. A critical cubic graph with a strictly positive Schwartz or Gaussian source need not possess a passive two-terminal bulk piece, and no comparison sends an arbitrary active cubic component into the certified graph family. The manuscript supplies neither a general Gamma monotonicity theorem nor an averaged B sign/negative-part estimate at the critical scale. Native first-current odd connectivity, positive Binder amplitude, collision-conditioned second moments and the non-Gaussian conformal limit are not established.

Root's input on the full reachable-domain/history argument is substantive author input and is not an independent review. The underlying KH finite theorem and all eleven formal coefficient identities remain credited to unit 3.3.3. DS's original-law component factorization remains credited to its author. No title, unit hierarchy, existing PASS label or finite numerical success was used in place of the stated assumptions and proofs.

At this raw-review freeze no author or peer manuscript was modified, no checker was executed, no graph search or current-count truncation was performed, and no blob/tree/commit/ref/Forum write was made by this reviewer. The complete review exists as a frozen in-memory string only. A later canonical adaptation, separately authorized preservation and actual path publication must each be recorded explicitly. This report does not presume any such future action.

**PASS for the exact 30963-byte raw d8386250cb1e3dcfc173e8ebe9ad9a3fbcbdfb12, within the reading, law, algebra-adoption and finite-scope boundaries above. No necessary correction identified.**

## 8. Complete final canonical read and exact dual binding

The preceding 31799 ASCII/UTF-8 bytes and 172 LF are the unchanged frozen raw-review prefix, SHA-256 eab4a6df645625292096e6907e7ba7c80078794d68a2f2d772851193c1059f3b, computed Git identity 8113cdc6091ca4a33db7aab96d05f72c157955fe. That computed prefix identity does not assert that the raw review was separately stored as an immutable object. No word of the prefix was rewritten when appending this final record.

The final canonical and complete reversible map were actually fetched from the repository after their actual preservation was reported. The reviewer independently read EVERY canonical line in ranges 1--100, 101--200 and 201--298, including all three replacement paragraphs, and read the complete 92-line map. The actual UTF-8 contents were hashed independently. The map has one non-ASCII superscript in its role/scope description; its correct UTF-8 length is 8250 bytes, not its JavaScript character count.

| Final object | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| TR canonical | abd75794581275475c4b39fe74952b3bd88520b4 | 31790 / 298 | 12af2273289b3acb0b8122ce2487f1015a2228876e6ddef96844d2bfb787d7e8 |
| Complete three-replacement map | f1e7ecd3fab6d194eb2841b58ee56edf309962c3 | 8250 / 92 | d19a88f7206915e0ff253eb92ff7e7233c633c03cbcac8b0986806f251c3aec9 |

Starting from the actual 30963-byte raw manuscript, all three exact replacements were applied, each matching exactly once. The result equals the complete actual canonical byte for byte. Starting from that canonical, the three inverse replacements in reverse order each match once and recover the complete original raw byte for byte, including its original SHA-256 and Git identity. This was checked from the full strings, not inferred from the map's verification booleans.

The changed logical lines are exactly 3, 294 and 298. Line 3 preserves the author and substantive root roles, identifies the later independent raw review, and adds the review/source-index navigation. Line 294 adds only a local link to the already adopted DS manuscript. Line 298 keeps the entire mathematical scope paragraph and appends the actual raw preservation and root coauthor-side read history. The new prose makes no additional claim of a checker execution, new source read or independent review by root.

Every one of the twenty-seven complete displayed mathematical blocks is byte-identical. The twenty-three tags are exactly TR1 through TR23 in their original order and are byte-identical. The actual graph assumptions, complete-current normalization, two-terminal trace, reachable-complement classification, full finite-history statement, direct-edge activities, KH independent-variable adoption, coefficient restrictions and all scope boundaries are unchanged. The canonical reread found no additional mathematical or wording correction necessary.

The complete-review path is work/review-two-terminal-current-trace-and-clearing.md, paired with work/two-terminal-current-trace-and-clearing.md and input/batch47-source-index.json in this unit. The navigation names a review which is now mathematically complete and exactly bound; attachment of these objects to a published tree/ref is a later action. The author's recorded loose-object preservation and the coordinator's reported coauthor-side full read are historical records, not independent evidence replacing the proof checks in this report.

The source and computation limits in the frozen prefix remain unchanged: all four relevant KH source objects were actually read at the fixed published pin, but no symbolic generator or finite-graph checker was rerun by this reviewer. No new numerical experiment or external source search was added during final binding. The finite exact reductions do not establish a general or critical B sign, a native individual-current odd law, a susceptibility-scale second moment or the original non-Gaussian conformal limit.

**Final verdict: PASS for the exact canonical abd75794581275475c4b39fe74952b3bd88520b4, with all original source, mathematical and role boundaries retained.** At this complete final-review freeze, no TR review object, tree, commit, ref or Forum entry has been written by this reviewer. Any separately authorized preservation and full readback must be recorded afterward.
