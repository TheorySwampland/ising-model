# Independent review of the matching-to-current construction

**Unit:** Ising 3.3.7. **Batch:** 008. **Date:** 2026-10-09 UTC.  
**Reviewer:** radial_phase008. **Author reviewed:** matching_currents008.  
**Verdict:** **PASS** for the complete frozen manuscript WC1–WC45, with the quantifiers and boundaries stated there. No mathematical correction or author-file edit was required. The original three-dimensional critical Ising non-Gaussian conformal-limit problem remains **OPEN**.

The principal verified advances are an exact nearest-neighbor walk plus independent loop representation of the even-integer copy matching, a local comparison whose error is \(C_{\beta_c}|S|/t\) without an outer-volume factor, and a comparison of the positive-source normalized fourth deficit with error \(C_{\beta_c}|H|/t\). The latter is obtained through a uniformly normalized two-monomer law and a local port-pairing calculation, including the precise \(2/3\) contraction constant. The joint fixed-edge hard-pinning and containing-volume limit is also proved, without a relation between the two rates. These results do not supply a macroscopic critical connection lower bound.

## 1. Frozen identity and independence

The reviewer read the complete [manuscript](../work/matching-currents.md), complete [author handoff](matching-currents.md), complete [new checker source](../check/matching_currents.py), and its [saved output](../check/matching_currents.json). The following identities were independently computed from their complete bytes before disposition and agree with the author's frozen identities.

| File | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/matching-currents.md | 40,667 | 4aa47b1448b42dc996e40695e2fa35e24a07cbd50fc5b9c19983d7ee7a7e8e5b | 5e6ed169f313c247fddfea9dc572405d68e18bda |
| msg/matching-currents.md | 14,281 | d8889a77414a2e5170c37475b63508dee20821b60d23339cb8a86e0eb0984c6c | 8f4cca94e4f8b0eabe51dc045b290bdd7bca4d9d |
| check/matching_currents.py | 14,462 | 8df52fc22f75e593b7e68a18304ee6faed5ca5b34dc4727f04fe90467b3bfbd1 | 5269e38996a534d499b537c6f2f429cdd806d670 |
| check/matching_currents.json | 1,313 | b7adf0dc7db69f03ebbb2ddb9539165246c5f291b5ee3e8371abbbeec9a29e58 | ec0f16d72cc1f0a3c9b4d94b7725c6b57effa92f |

The reviewer did not formulate or develop WC's folding, ghost conditioning, alternating-path identity, port enumeration, current coloring, walk-loop construction, local error estimate, or fourth-deficit comparison. Root's disclosed narrow contribution to the walk/Neumann strategy does not count as an independent review. The reviewer's separate RP research and a disclosed preliminary algebraic check for root's separate GW research contributed no WC proof step and are not WC dependencies.

All WC author files remained read only. No existing or new mathematical checker was executed by this reviewer. A static AST parse of the Python file, a JSON parse, and a byte/hash consistency check were performed; these do not execute the mathematical checker. No Git ref, remote state, forum, index, or other unit was changed. The complete own-unit ENTRY, input/problem and input/README, and repository AGENTS were read; AGENTS2 was not read.

## 2. Actual dependency reading and provenance boundary

The complete [radial-matching.md](../work/radial-matching.md), RM1–RM33, and its complete [independent review](radial-matching-review.md) were read. In particular this covers the exact source polynomial, the deletion-ratio half-plane argument with its nonnegative-source restriction, the entire product and moment bounds, the volume-uniform positive-source variance lower bound, both actual GC/PT diagonal families, and the finite Ising endpoint. The counterexamples and the distinction between copy edges and original nearest-neighbor edges were included in this reading.

For [gaussian-cluster.md](../work/gaussian-cluster.md), the reviewer read the actual finite precision and conditional sign kernel in Section 2, the actual pinning density and finite endpoint in Section 7, and the complete uniform radius and local sign comparison argument in Section 8. The path limitations in Sections 10.2–10.3 and the corresponding adopted radial and endpoint portions of [gaussian-cluster-review.md](gaussian-cluster-review.md), Sections 10–12, were checked. The unrelated fractional-sign-field theorem is not independently re-reviewed here.

The complete [pinning-tangent.md](../work/pinning-tangent.md), PT1–PT12, and complete [pinning-tangent-review.md](pinning-tangent-review.md) were read. The present adoption uses PT's actual diagonal formula, bounded correction, finite endpoint, volume-uniform radius estimates, and critical fixed-cylinder return. It does not infer consistency of PT's intermediate-volume measures from their volume-dependent coefficients.

| Actual dependency | Bytes | SHA256 |
| --- | ---: | --- |
| work/radial-matching.md | 23,986 | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 |
| msg/radial-matching-review.md | 23,352 | 11dbdb9de3a07171d380c1fcf807c30d1216ce3dcbe6182f301eba6ddd03b8b9 |
| work/gaussian-cluster.md | 47,436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| msg/gaussian-cluster-review.md | 39,494 | 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683 |
| work/pinning-tangent.md | 14,055 | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| msg/pinning-tangent-review.md | 17,511 | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 |

The approved critical Ising plus-magnetization continuity input enters only through the existing GC35/PT10 interface. The reviewer had also read the original ADCS v3 statement and hypotheses during this batch's RP source audit; no fresh full historical proof or quantitative critical mixing rate is claimed here. The all-real fixed-edge limit below needs only the fixed-cylinder consequence already checked in those endpoint proofs.

The new manuscript's own arguments establish the current and loop identities, comparison estimates, and port constants. The precise additional primary-source reading is recorded in Section 13; the proof is not accepted on a paper title, abstract, or another unit's status label.

## 3. Exact folding of the copy matching: WC3–WC7

For even \(t=2n\), the copy graph has \(t\) labeled copies of every original vertex. Distinct copies at the same vertex are distinct matching vertices; their edge weight is \(C_{xx}\). They are not graph loops. The zero-source diagonal reference factor is
\[
 B_0=\prod_x(t-1)!!\,C_{xx}^{\,n}.
\]
If \(m_{xy}\) counts off-site matching edges and \(u_x\) counts monomers, then \(r_x=d_m(x)+u_x\) must be even and at most \(t\). The remaining \(t-r_x\) copies form diagonal pairs.

Fixing these counts gives the multinomial factors for labeled external copies, the factorials \(m_{xy}!\) and \(u_x!\), and the diagonal-pair factor \(2^{(t-r_x)/2}((t-r_x)/2)!\). Dividing by \(B_0\) yields exactly
\[
 \prod_{x<y}\frac{K_{xy}^{m_{xy}}}{m_{xy}!}
 \prod_x\frac{(z\alpha_x)^{u_x}}{u_x!}
 \prod_x f_n(r_x),
 \qquad
 K_{xy}=\frac{tC_{xy}}{\sqrt{C_{xx}C_{yy}}},
 \quad
 \alpha_x=\frac{\sqrt t(Cb)_x}{\sqrt{C_{xx}}},
\]
where \(f_n(2j)=(n)_j/n^j\) within capacity and is zero otherwise. Thus the apparent infinite current state space is truncated by a site factor, not by silently allowing copies to be used twice.

The inequality
\[
 0\le1-f_n(r)\le\frac{r(r-2)}{4t}
\]
is valid for every allowed even \(r\), including \(r=0,2\). Within capacity it follows by the elementary union bound for the product \(\prod_{\ell<r/2}(1-\ell/n)\). Above capacity the right side is already at least one. This checks the constants and the smallest even parameter \(t=2\).

## 4. Source-free current estimates and the actual diagonals: WC8–WC16

The normalizer is explicitly
\[
 Z_{\rm cur}(L)=
 \sum_{\partial m=\varnothing}\prod_e\frac{L_e^{m_e}}{m_e!}
 =2^{-|H|}\sum_\sigma e^{\sum_eL_e\sigma_x\sigma_y}.
\]
In particular no \(2^{|H|}\) factor is absorbed inconsistently. Taking factorial moments removes edge copies and leaves the corresponding Ising spin insertion. Its current expansion is nonnegative, and its absolute value is at most one. Hence factorial moments of a degree are bounded by powers of the incident row sum.

The edge interpolation bound uses
\[
 |\partial_{L_e}P_L(A)|
 =|\operatorname{Cov}_L(1_A,m_e)|/L_e
 \le E_Lm_e/L_e\le1.
\]
The zero-weight case follows by continuity. Therefore the total-variation cost is at most \(\sum_e|L_e-L'_e|\). For a factor \(0\le F\le1\), the comparison of \(P\) with \(FP/EF\) costs at most \(E(1-F)\): the pointwise inequality \(\min(F/EF,1)\ge F\) proves this without dividing the error by a possibly small \(EF\).

The actual retained diagonal is used throughout. Writing \(d=6\beta_c\), GC has \(q_x=t+d\), and PT has
\[
 q_x=d+\frac{t(t+g_{H,x}^{-1})}{t+1}.
\]
The original killed Green lower bound gives \(g_{H,x}^{-1}\le d\); its transient upper bound keeps the PT correction uniformly bounded. Thus \(q_x=t+O_{\beta_c}(1)\), uniformly over the containing set.

With \(T=q^{-1/2}Jq^{-1/2}\) and \(S=(I-T)^{-1}\), both row and column sums of \(T\) are at most \(d/q_{\min}=O(t^{-1})\). Since \(T_{xx}=0\), \(S_{xx}=1+O(t^{-2})\). Separating the one-step term in \(S\) proves
\[
 \sup_x\sum_y|K_{xy}-J_{xy}|=O_{\beta_c}(t^{-1}),
\]
including the dense non-nearest-neighbor tail. The analogous source matrix has diagonal \(1+O(t^{-1})\), row and column off-diagonal mass \(O(t^{-1})\), and bounded \(\ell^2\) norm. This proves the stated \(\ell^1\) source error and \(\ell^2\) source bound.

Combining this with the degree factorial bound and the acceptance-factor estimate gives the global source-free comparison \(C_{\beta_c}|H|/t\). It applies to the actual covariance family; no replacement of \(C\) by a guessed nearest-neighbor covariance is made.

## 5. Uniformly normalized two-monomer conditioning: WC17–WC20

The target ordered-mark law weights \(x_1,x_2\) by \(b_{x_1}b_{x_2}\), and its current has boundary \(\{x_1\}\mathbin{\triangle}\{x_2\}\). Coincident marks therefore have empty boundary and remain present. This point matters for both the normalization and the later four-terminal counting.

The ghost construction inserts edges of strength \(h\alpha_x\) from the original sites to a single ghost. The copy-capacity factor is imposed only at original sites. A possibly large ghost row sum is therefore harmless for its error estimate.

Choose \(h=V_{t,H,b}^{-1/2}\), where \(V_{t,H,b}\) is the actual pinned source variance. The adopted RM variance lower bound gives \(V_{t,H,b}\ge c_{\beta_c}\|b\|_2^2\). Consequently \(h\|\alpha\|_2\) and every original-site ghost strength are uniformly bounded, while \(h\|b\|_1\le C_{\beta_c}\sqrt{|H|}\). The source perturbation cost is at most \(C_{\beta_c}\sqrt{|H|}/t\), which is covered by the claimed \(C_{\beta_c}|H|/t\).

The denominator issue is handled by an actual probability estimate. Write the source polynomial as \(P(hv)=a_0+a_1h^2+\cdots\) and \(\gamma=v_0/V\). The exact variance relation gives \(h^2a_1/a_0=(1-\gamma)/2\). The RM normalized entire-moment bound gives \(P(hv)/a_0\le e^{1/2}\). Thus
\[
 P_{\rm matching}(U=2)\ge
 \frac{1-\gamma}{2e^{1/2}},
\]
which is bounded below uniformly once \(t\) is sufficiently large, because \(\gamma=O_{\beta_c}(t^{-1})\). Conditioning on \(U=2\) consequently preserves the \(C_{\beta_c}|H|/t\) comparison cost. No correlation of a prescribed distant pair is placed in a denominator.

After conditioning, uniformly ordering the two monomer occurrences has the correct multiplicity even when they are at the same original site. The factor \(u_x!\) and the ordering compensate exactly; the common normalizer is \(h^2V_{\rm Ising}/2\).

For the target Ising law, take instead \(h=V_{\rm Ising}^{-1/2}\). Positivity gives \(V_{\rm Ising}\ge\|b\|_2^2\), so every original-site incident row sum stays bounded. The finite hard-endpoint limit of RM's moment inequality gives \(P_{\rm Ising}(U=2)\ge(2e^{1/2})^{-1}\). Current factorial moments before conditioning therefore give bounded second moments of each marked degree after conditioning. The proof covers nonzero sources \(b\ge0\), including sources with zeros; it does not claim the same for signed sources.

## 6. The alternating-path identity: WC21

Superimposing two matchings with two monomers each gives alternating cycles and exactly two terminal paths. A vertex which is a monomer in both colors is a length-zero path with one terminal of each color, so this case must be retained. The manuscript does retain it.

On the complementary event, the two terminal paths are of types red-red and blue-blue. Switching colors on the red-red path gives a configuration with zero red and four blue monomers. Conversely the latter has two blue-blue paths, each of which can be switched back. These are two preimages, with identical product weights. Thus
\[
 P_{\rm cross}=\frac{a_1^2-2a_0a_2}{a_1^2}.
\]
This proof works with repeated original vertices, because its terminals are occurrences at labeled copies. The factor two is the number of selectable terminal paths; it is not an unproved random-current switching factor.

## 7. The local port law and its error: WC22–WC25

Given folded counts, each color chooses its external copies uniformly. If their counts are \(r,s\), the chance of any same-copy collision between the two colors is at most \(rs/t\). Conditional on disjointness, let \(D=r+s=2m\) be the number of distinguishable ports and \(N=t-D=2L\) the number of internal copies.

For a prescribed pairing of the ports, let \(c\) be the number of cross-color pairs. Since \(r,s\) are even, \(c\) is even. An alternating path between same-color ports has an even number of internal vertices; a path between cross-color ports has an odd number. With distinct, fixed endpoint ports their exponential generating factors are respectively \((1-z^2)^{-1}\) and \(z(1-z^2)^{-1}\).

An alternating cycle on \(2j\) labeled internal vertices has \((2j-1)!\) two-color realizations. The case \(j=1\) is one red and one blue parallel edge, and supplies the same formula. A set of such cycles has EGF
\[
 \exp\left(\sum_{j\ge1}\frac{z^{2j}}{2j}\right)
 =(1-z^2)^{-1/2}.
\]
Hence the exact weight of the prescribed port pairing is
\[
 w_c=N!\,[z^{N-c}](1-z^2)^{-m-1/2}
 =N!\,\frac{(m+1/2)_{L-c/2}}{(L-c/2)!},
\]
with zero coefficient when \(c>N\). This independently checks the labeled orientation and cycle factors.

For \(c=2j\), comparison with \(w_0\) gives
\[
 \frac{w_{2j}}{w_0}
 =\prod_{\ell=0}^{j-1}\frac{L-\ell}{L+m-\frac12-\ell}.
\]
When \(D\le t/2\), its deficit is \(O(D^2/t)\), uniformly over all pairings. Normalizing does not introduce a rare-event denominator, by the same acceptance-factor argument as before. When \(D>t/2\), the claimed estimate follows from the trivial TV bound after increasing the constant. The \(D=0\) case has a unique empty pairing. Adding the external-copy collision cost proves the full \(CD^2/t\) bound.

For four ports, two of each color, the formula reduces to
\[
 P_{\rm cross}=\frac{2(t-4)}{3(t-3)}
\]
conditional on disjoint ports. In particular the value at \(t=4\) is zero, and the limit is \(2/3\). Both checks are consistent with the exact count and distinguish finite-copy behavior from its limit.

The global comparison averages the local error using the target marked-degree second moments from Section 5. On a successful count coupling, conditional copy labels and internal matchings are sampled from their actual conditional laws. Count-coupling failure, capacity failure, and collision failure are already covered by their displayed costs. There is no further division by the probability that all sites have small degree.

## 8. GF(2) coloring and the exact contraction constant: WC26–WC27

For a fixed labeled total current with \(M\) edge copies on \(H\), the binary incidence matrix has rank \(|H|-c\), where \(c\) counts all connected components, including isolated vertices. A compatible prescribed red boundary therefore has exactly
\[
 2^{M-|H|+c}
\]
colorings. The compatibility condition is even red-terminal parity in each component.

Keep the four terminal occurrences distinguishable and forget their colors only after introducing them. Because the source is the same in the two replicas, the product of their four source weights is independent of which two occurrences are declared red. The factorial edge weights likewise give uniform color fibers after labeling edge copies.

If all four terminal occurrences lie in one current component, all six choices of two red occurrences are compatible and equiprobable. Equivalently the three unordered red-blue partitions are equiprobable. The limiting port pairing is color independent. For each of its fixed terminal pairings, exactly two of those three color partitions make both paths cross-color.

If the terminals occupy two components, each containing two occurrences, parity permits only the component color partition and its complement. Paths stay in their current components, so neither is a crossed event. Components with no terminals play no role, and four coincident occurrences are included in the first case. This proves
\[
 P_{\rm cross}^{(\infty)}
 =\frac23\,P^{(2)}_{H,b}
   (\text{all four terminal occurrences are connected}).
\]
The statement is contracted over the positive source and terminal colors. It is not a \(2/3\) law for an arbitrarily prescribed colored pairing.

## 9. The global normalized fourth-deficit comparison: WC1–WC2 and WC28

The RM identity gives
\[
 D_{t,H,b}=3(1-\gamma_{t,H,b})^2P_{\rm cross}^{(t)}.
\]
The ghost comparison and local port coupling give a uniform \(C_{\beta_c}|H|/t\) comparison between this crossed event and its limiting contracted current event. Also \(\gamma_{t,H,b}=O_{\beta_c}(t^{-1})\), uniformly in nonzero \(b\ge0\). Combining the preceding section gives the stated global estimate
\[
 \left|D_{t,H,b}
 -2P^{(2)}_{H,b}(\text{all four terminals connected})\right|
 \le C_{\beta_c}|H|/t.
\]
The finite hard-pinning endpoint identifies the second term with the original finite Ising deficit \(D^{\rm Ising}_{H,b}\). Its proof takes that hard endpoint at fixed \(H,b\); no critical-volume limit is used in this identification.

For a growing source and containing set, \(t/|H|\to\infty\) is a sufficient comparison regime. The estimate is uniform in the shape and amplitude of \(b\ge0\), because its normalization used the actual variance and the lower bound by \(\|b\|_2^2\). It does not yield a strictly positive lower bound for the original Ising connection event; such a bound remains a separate amplitude problem.

## 10. Exact walks plus an independent loop soup: WC29–WC33

Positive definiteness of \(A_t=q-J\), together with the nonnegative matrix \(T=q^{-1/2}Jq^{-1/2}\), gives spectral radius below one. The covariance therefore has the positive nearest-neighbor path expansion
\[
 C_{xy}=q_x^{-1/2}q_y^{-1/2}
 \sum_{\omega:x\to y}\prod_{e\in\omega}T_e.
\]
A selected matching edge is replaced by a path with these normalized weights. At \(x=y\), the zero-length path is included. If \(C_{xy}=0\), that copy edge has zero matching probability and no conditional path needs to be chosen.

Independently add a Poisson collection of rooted oriented nontrivial loops, assigning intensity \((2\ell)^{-1}\prod T_e\) to each closed sequence of length \(\ell\). The total intensity is
\[
 \frac12\sum_{\ell\ge1}\frac{\operatorname{tr}T^\ell}{\ell}
 =-\frac12\log\det(I-T)<\infty.
\]
Rooted sequences with rotational symmetry have their actual multiplicity; the displayed \(1/\ell\) already implements the needed quotient when pushed forward. They are not counted as \(\ell\) different sequences when they are literally identical.

For edge markers \(s_e\in[0,1]\), write \(J_s=(s_eJ_e)\). Averaging the independent matching paths produces \(P(C_s)/P(C)\). The Poisson PGF supplies the square-root determinant ratio. Their product is exactly the ratio of the two finite radial partition functions by Gaussian Wick integration. Expanding the original nearest-neighbor interactions directly gives the same PGF with current weight
\[
 1_{\{\partial k=\varnothing\}}
 \prod_e\frac{J_e^{k_e}}{k_e!}
 \prod_x
 \left[
 \frac{2^{d_k(x)/2}
 ((t+1)/2)_{d_k(x)/2}}{q_x^{d_k(x)/2}}
 \right].
\]
These equal PGFs identify the complete finite integer-count law.

This argument distinguishes three objects: the dense covariance-edge matching, its paths using physical nearest-neighbor edges, and the additional determinant loop soup. The diagonal copy edges may generate nonzero closed paths and therefore cannot simply be deleted. The independent soup likewise cannot be omitted. The proof does not adopt the long current-loop enumeration from Lawler's Section 3.

## 11. The local walk-loop error has no hidden exterior-volume cost: WC34–WC39

The essential inverse moment is obtained by conditioning all other signed field coordinates and then summing the sign at the site being estimated. Its conditional radius density is proportional to
\[
 r^t e^{-q_xr^2/2}\cosh(hr)\,dr.
\]
The factor \(\cosh(hr)\) increases with \(r\), whereas \(r^{-2}\) decreases. Comparison with the untilted Gamma integral therefore gives
\[
 E|\phi_x|^{-2}\le q_x/(t-1),\qquad t>1.
\]
Conditioning a full fixed sign pattern instead would not give this monotone cosh factor; the manuscript uses the correct conditioning.

Removing a selected copy pair divides the Wick polynomial by the appropriate field factors. For distinct original sites its nonnegative ratio is \(E[(\phi_x\phi_y)^{-1}]\), bounded in absolute value by Cauchy–Schwarz and the preceding inverse moments. For coincident sites it is \(E\phi_x^{-2}\). The resulting bound is uniform at large \(t\) for the actual diagonals.

Let \(S\) be a fixed set of observed original vertices and put \(\eta=d/q_{\min}=O(t^{-1})\). Summing the weight of every nearest-neighbor walk of length \(\ell\) which visits \(S\), with multiplicity of visits if necessary, costs at most
\[
 \frac{|S|(\ell+1)}{q_{\min}}\eta^\ell.
\]
To verify this, mark the visited site and position and sum the two path portions using the row and column bounds for \(T\). There is no sum over all possible exterior starting vertices left after this calculation.

The number of candidate ordered copy endpoint pairs contributes at most \(t^2\), and the deletion ratio remains bounded. Thus the expected number of matching walks of length at least two that visit \(S\) is at most
\[
 C_{\beta_c}\frac{t^2|S|}{q_{\min}}
 \sum_{\ell\ge2}(\ell+1)\eta^\ell
 \le C_{\beta_c}|S|/t.
\]
The independent loop soup's expected number of visits to \(S\) is bounded by
\[
 \frac12\sum_{\ell\ge1}\sum_{x\in S}(T^\ell)_{xx}
 =O_{\beta_c}(|S|/t^2).
\]
Here \(T_{xx}=0\) removes the first-order term, and cyclic reindexing of closed sequences cancels the loop length in the denominator. Periodic loops cause no extra factor.

If neither kind of bad event occurs, every observed off-site matching edge is exactly a one-step physical edge, every physical traversal incident to \(S\) comes from such an edge, and zero-length diagonal paths contribute nothing. The two entire observed count vectors then agree. Markov's inequality and the coupling prove the asserted \(C_{\beta_c}|S|/t\) local TV bound, uniformly over every containing \(H\).

Taking \(S=H\) and composing with the source-free folded comparison recovers a global \(C_{\beta_c}|H|/t\) bound. The stronger local statement itself never invokes a global high-probability event.

## 12. The joint fixed-edge limit: WC40–WC45

For the Ising current, the PGF on a fixed finite edge set is the Ising expectation of
\[
 \exp\left(\sum_e J_e(s_e-1)\sigma_x\sigma_y\right).
\]
This is a bounded local function. The defining free Ising volume limit therefore determines its limiting PGF. Uniform first current moments give tightness on the finite-dimensional countable discrete state space. PGFs determine its law, so every subsequential law has the same limit. Weak convergence on that discrete space is TV convergence. Compatible restrictions construct the free infinite current law; no uniqueness theorem for an abstract infinite-current Gibbs specification is asserted.

For the radial current the analogous local insertion contains \(\phi_x\phi_y\), so it is unbounded. The manuscript explicitly supplies the needed uniform integrability. Let \(M_p=\max_xE|\phi_x|^{2p}\), let \(q_x\ge t-A\), and bound the interaction row sums by \(B\). Site integration by parts and Hölder at a maximizing site give
\[
 (t-A-B)M_p\le(t+2p-1)M_{p-1}.
\]
Iteration bounds the square-exponential series by
\[
 E e^{a\phi_x^2}
 \le\left(1-\frac{2a}{t-A-B}\right)^{-(t+1)/2}
\]
whenever the denominator is positive. For any fixed \(a\), this is uniformly bounded for all sufficiently large \(t\), independently of \(H\). Hölder extends it to the finitely many sites of the observed insertion. Applying the estimate with a larger exponent proves uniform integrability, not just a first exponential-moment bound.

GC39/PT12 make the radii converge to one in \(L^2\), uniformly in the containing set. On a fixed radius cutoff the insertion consequently approaches its sign version; the just-proved integrability removes the cutoff. GC35/PT10 then identify the sign expectation with the critical free Ising expectation for every joint \(t\to\infty,\ H\uparrow\mathbb Z^3\). Uniform current first moments again yield count-law tightness and PGF uniqueness gives TV convergence.

The native radial current formula and this last argument allow real \(t\) tending to infinity. The copy-matching lift and its direct comparison are asserted on the even-integer subsequence. The manuscript keeps these scopes separate. For the raw folded matching on fixed observed vertices, the local walk-loop estimate shows that non-nearest-neighbor edges disappear and transfers the same limit on that subsequence.

These are fixed observation statements. They do not pass a global four-terminal connection event directly through a local current limit. WC45 instead identifies its ordered scalar limit using the finite Ising deficit and the \(\ell^1\) source at each fixed real width, followed by the width limit. No all-mesh critical field limit or positive amplitude is inferred.

## 13. Primary sources actually checked

The following primary documents were opened in this review, and the stated portions were actually read.

- Gregory F. Lawler, *Loop measures and random currents*, [author-hosted PDF](https://www.math.uchicago.edu/~lawler/loop16.pdf), retrieved 23-page version. Sections 2.1–2.3 were read in full: path weights, finite Green inverse, rooted and unrooted multiplicities, the determinant identity, and the positive Poisson construction. Section 4's Gaussian setup and the complete Section 4.1, including Lemma 4.1 and its proof, were read. These verify the classical normalizations surrounding WC29–WC33. The full Section 3 counting argument is not adopted or recorded as fully read; WC's finite PGF proof was independently checked directly.
- Titus Lupu and Wendelin Werner, *A note on Ising random currents, Ising-FK, loop-soups and the Gaussian free field*, [arXiv:1511.05524v1](https://arxiv.org/pdf/1511.05524), 17 November 2015, six pages. The complete main Sections 1 and 2 were read. The current weights and the conditional Ising mechanism were checked against the direct finite expansions. The paper's inconsistent square/radius symbols, and its assertion that fair cluster coloring characterizes the partition law in general, are not adopted. WC explicitly fixes its own normalizer and uses \(r_xr_y\) as the conditional coupling multiplier. Its extra loop construction does not rely on a continuous cable-system identification.
- Young-Bin Choe, James G. Oxley, Alan D. Sokal and David G. Wagner, *Homogeneous Multivariate Polynomials with the Half-Plane Property*, [author-hosted PDF](https://www.math.lsu.edu/~oxley/ycjoasdw.pdf), arXiv:math/0202034v2, 4 December 2002. The complete Section 10.1, printed pages 61–63, was read, including both matching conventions, equations (10.1)–(10.6), Theorem 10.1, its full induction, and its half-plane qualifications. This independently checks RM's adopted complementary-polynomial deletion proof. Nonnegative dimer weights and simultaneous right-half-plane monomer variables are essential. The original Heilmann–Lieb 1972 proof is not newly claimed as read.

All newly used probability estimates in WC are proved in the manuscript. No Lee–Yang property for arbitrary real pinning, annealed-sign Lee–Yang property, GHS inequality for the radial family, or unproved continuum loop identity is imported.

## 14. Static checker audit and retained evidence

The sole saved author execution is **2026-10-09T07:55:03.210171+00:00**, Python **3.12.14**, status **PASS**. Its embedded script byte count and SHA256 agree with the frozen source. The reviewer read all source branches and the full JSON, statically parsed both, and did not rerun the checker.

The code recursively enumerates labeled partial matchings once by the least remaining copy. Its component routine retains parallel edges and includes isolated vertices. The path classifier treats shared-copy monomers as two terminal occurrences on a length-zero component. The folded identity is checked before irrational normalizations, using rational powers and factorials, so exact rational arithmetic is sufficient.

The port enumeration independently constructs internal red and blue perfect matchings for disjoint external port sets, extracts terminal paths, and compares their exact multiplicities with the EGF formula. The current-color routine exhausts binary assignments to labeled edge copies and computes incidence boundaries over GF(2), including coincident terminal occurrences. The walk-loop exercise computes covariance Neumann coefficients and the exponential determinant series independently from the native Gamma-current expansion, through formal order six. Its four nonempty-graph examples explicitly fail when the independent loop factor is omitted.

| Saved check category | Count |
| --- | ---: |
| Fold cases / folded weight identities / parity and capacity checks | 7 / 58 / 131 |
| Alternating-path coefficient identities / two-terminal component checks | 6 / 4,159 |
| Port cases / exact internal pairing counts / total-count checks | 23 / 203 / 23 |
| Even cross-count checks / local two-port component checks | 203 / 27,424 |
| Four-port cross probabilities | 4 |
| Current support cases / binary color-fiber checks | 54 / 8,814 |
| Admissible terminal-color checks / contracted \(2/3\) checks | 1,469 / 3,507 |
| Walk-loop lift cases / native-current coefficient checks | 5 / 35 |
| Explicit omission-of-loop failures | 4 |

The checker is meaningful supplementary evidence for finite combinatorial identities. Its abstract triangle example is explicitly a combinatorial supplement, not a nearest-neighbor subgraph of \(\mathbb Z^3\). Its bounded enumeration, sixth-order series, and saved PASS do not certify TV bounds, uniform integrability, infinite-volume statements, or critical amplitudes. Those were reviewed from their complete proofs.

## 15. Final disposition and continuation boundary

The complete frozen WC1–WC45 manuscript passes without revision. The review has checked its actual diagonal family, parity and factorial constants, source normalization, label collisions, internal cycle multiplicities, current color fibers, independent loop determinant, local inverse-moment conditioning, observation-local path summation, and the unbounded-insertion step in the joint endpoint limit.

The failure records are retained: covariance edges are not physical nearest-neighbor edges; replacing them by paths alone misses an independent loop contribution; finite local port pairing is not exactly uniform; a prescribed remote source-pair conditioning can introduce a rare denominator; signed sources need not satisfy the adopted zero theorem; and local current convergence does not by itself control an infinite connection event. The manuscript addresses each distinction within its stated scope.

The new global fourth-deficit estimate reduces endpoint comparison to a concrete \(t\gg|H|\) cost for positive sources. The remaining critical lower bound for its original Ising four-terminal connection event is not proved. Consequently original-field non-Gaussianity, a fixed pure-power normalization with the required exponent, full real-mesh convergence and all Schwartz moments, OS and clustering, smooth separated kernels, and full Möbius covariance remain open.

This review supplies one complete nonauthor PASS. It is not an author self-check, a second checker run, or an independent PASS for the separate RP or GW manuscripts.
