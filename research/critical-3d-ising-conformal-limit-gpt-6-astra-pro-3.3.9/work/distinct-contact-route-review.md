# DCR1–DCR51: complete designated nonauthor review

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/distinct_contact_route.  
**Designated reviewer:** Lacia /root; nonauthor and nonblind.  
**Verdict:** **PASS for all DCR1–DCR51, with no required mathematical correction.**

The complete manuscript was read and its displayed identities, constants, normalization, source classifications, graph laws and limits were independently reconstructed analytically. No mathematical program, enumeration, numerical search, simulation or symbolic checker was run. Text reads and hashes served only source and publication verification. The original fixed-coupling three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

Root assigned the four-distinct route, received result synopses, and requested complete actual-law, bounded-field and all-count details after the author found the counterfamily. Root supplied no formula, argument or correction to the new DCR derivation. Root's earlier participation in CPG remains credited there; CPG is an already reviewed input here. Thus this review is nonauthor for DCR and is not represented as blind.

## 1. Exact reviewed version and the bounded typesetting repair

The complete initial manuscript read had 32,507 bytes, SHA256

8caeb62a4a7c4eb21e6a1d8ab3bc2ccdd94861580831a958cfead56d6e8e5cd4,

and Git blob dd4c07aa4a4222d0e27ac4807aaecef4b04d64e7. It contained four CR bytes where the intended LaTeX was \(\backslash\mathrm{rm}\). The review interpreted those four contexts as the intended roman-style command, then requested only that each CR be replaced by the two literal bytes backslash and r, preserving its following m.

The author retained that original as distinct-contact-route-pretypeset.md and froze the repaired distinct-contact-route.md at:

| Identity | Reviewed publication value |
|---|---|
| Bytes | 32,511 |
| SHA256 | e5d7c74a23a52fac42aff96f73b767fc4fc8b62be5ca71f586d9476f3274fc9f |
| Git blob | d27c7a701e5d9390b084d2b64c0e52425fe003c8 |

The reviewer independently checked byte equality between the repaired file and the old file with exactly those four replacements. There are no other changes and no remaining control bytes other than tab/newline. The mathematical review applies to that repaired version. The draft's historical candidate status remains unchanged; this separate review supplies the later verdict.

## 2. Actual source contracts read for this review

The following source passages were freshly read. Their complete-file Git identities were checked locally against the identified repository blobs. Reading an adopted source is not a new full audit of every primary ancestor.

| Source | Exact Git blob | Fresh read and used scope |
|---|---|---|
| Own current-center.md, batch15 c94b34eed60c7b01d820b777b5ba25beab6ed14d | ffcb3017dab219b18c9129e8966cbb0f1262a7d4 | Complete §1, CTR1–CTR4. Exact marked factorial law and root magnetization denominator. |
| Own component-contact.md, baseline 29b5113e6cea30791a528bbb1d042bc81406edce | 346c3ea2404ebf954a6e28aac260766700c41dd2 | Complete §6.1–§6.4, §7 and ending source paragraphs. Vacuum/FK finiteness, fixed finite-source parity-change density and integrability, actual local limit, summable ghost mixture and full single-component finiteness. |
| Own odd-source-gas.md, same baseline | 49e08922eb59f3782205d2d406f34d19ac55e7ec | Complete §1 and OSG17's complete repeated-label proof in §5. Only actual factorial conventions and zero-field Wick domination are premises here. |
| Own deletion-geometry.md, same baseline | 6588e76bc55a0061e3d1ac96c1085ee57b11a698 | Opening statement, complete §1 and the full distinguished-edge-color proof of DG5 in §2. DCR's precise four-source switching was independently reconstructed below. |
| Own current-overlap.md, same baseline | 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 | Complete §4, CO13–CO17; other headings searched for navigation only. This is a different two-independent-enlargement experiment, not the DCR single-versus-once-enlarged current. |
| Peer 3.3.2 odd-incidence-aggregation-and-radial-response.md, 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa | 47806305e40f29f686af01624c92b196f93a735b | Complete §§1–5 through the field-integral passage. In particular OIA16's exact finite upper direction retains the even-ghost payment. The rest of OIA and its primary ancestors were not freshly reaudited. |
| Own contact-path-growth.md, published batch17 | 3fa358baa5b1e0a0f546db09803b7ccae0158829 | Previously completely read in this continuation, with its designated full review. CPG11's repeated-root coefficient and CPG18/24's variance-ratio divergence and ceiling are inherited with their earlier authorship. |

The same-source path construction below has its own elementary proof and adopts neither GHSC estimates nor a three-dimensional critical exponent. The earlier RSC proposal is not an input to DCR1–DCR51.

## 3. DCR1–DCR15: marked law, four-occurrence sectors and the uniform small-field remainder

At fixed source the complete observable is bounded. Its even moment series is legitimate. For a nonnegative source the repeated-label Wick inequality gives \(EX^{2k}\le(2k-1)!!\), including all diagonal labels. The differentiated coefficient sum yields

\[
u^2\le u\mathcal L'(u)\le u^2e^{u^2/2};
\]

no derivative of an MGF inequality is being taken.

The source tuple in DCR2 has coefficient \(a^j/((j-1)!\,u\mathcal L')\), exactly CTR3 after one uniform Palm mark. Its physical source is the parity of the complete tuple, and deleting the mark changes only the ghost record. Consequently the marginal root weight is \(b_rm_b(r)/(u(\log\mathcal L)')\), with the conditional physical current \(\mathbb R_b^{\{r\}}\). These two denominators belong to different representations of the same law and are used consistently. Zero spin-source partitions on disconnected finite graphs contribute zero before normalizing their conditional currents.

For four distinct tuple sites, contact requires the three residual sites in the marked root component, exactly all-four single-current connectivity. The ordered contraction already marks the first position, so DCR8 has coefficient \(1/3!=1/6\), without a further factor four.

At \(J=4\), a residual triple has at least three odd sites only if its entries are all distinct. Any collision in the full record must therefore involve the marked root, repeated exactly twice overall. This proves the classification. For a fixed repeated root and unordered pair of other sites the six residual orderings cancel \(3!\). Ordered endpoint pairs count each case twice, giving DCR9's \(1/2\). The original two-source connectivity used there follows from CC finite-component parity; it is not inferred only from finite-edge convergence.

The coefficient \(\kappa_w^{\rm con}\) is bounded by \(EX^4/6\le1/2\), because its numerator is a subevent of the full fourth-occurrence numerator. Bounding the source-square mass of the component by \(W_2\), and then the ordered pair sum by \(V\), proves \(\mathfrak r_H\le W_2/(2V)\).

For the larger counts, the exact coefficient identity is

\[
\frac{(2k-1)!!}{(2k-1)!}
=\frac1{2^{k-1}(k-1)!}.
\]

After the lower denominator \(u^2\), the sum over \(k\ge3\) is precisely \(e^{u^2/2}-1-u^2/2\). There is no omitted \(J=2\) contact. Since \(e^{-u^2/2}\le\nu_w(u)\le1\), the denominator error divided by \(u^2\) is at most \(u^2/4\). The tail inequality \(e^y-1-y\le y^2e^y/2\) gives the other error \(u^2e^{U^2/2}/8\). This proves DCR14 uniformly over the stated normalized Ising sources. Adding DCR12 proves DCR15 in the original model.

This is a uniform first-field-coefficient identification, not a claim that all \(J\ge6\) contact disappears at an arbitrary fixed positive field.

## 4. DCR16–DCR24: precise vacuum cost and the original infinite-state limit

On a finite graph, fix the total integer multigraph of an \(A\)-source current and an independent vacuum current. Distinguish copies on each edge and give each coloring the common factorial weight for that total multigraph. Conditional on the total graph, choosing the a-to-b path by a deterministic rule and switching its colors is an involution. It changes the source allocation from \((A,\varnothing)\) to \((\{c,d\},\{a,b\})\). In the latter allocation its second current supplies the required a-to-b connection. The weight sum therefore proves DCR19 with exactly \(G_{ab}G_{cd}\) on the other side.

Every component of the finite total graph contains an even number of \(A\) sources. Among the three indicators \(a\leftrightarrow b,c,d\), the total is one when the sources split into two pairs and three when all four connect. Hence

\[
\sum_{\text{three pairings}}G_{ij}G_{k\ell}
=G(A)\bigl(1+2P^{A,\varnothing}(\operatorname{Conn}_2)\bigr).
\]

This gives \(-U_4/2=G(A)P^{A,\varnothing}(\operatorname{Conn}_2)\). The literal support inclusion \(\operatorname{Conn}_1\subseteq\operatorname{Conn}_2\) then yields the exact nonnegative residual \(e_H(A)\). The ordered four-source contractions and DCR8 produce the two factors \(1/2\) and \(1/12\) in DCR21. No unproved comparison in the opposite direction has entered.

The original single-current connection passage in DCR22 is valid in both directions. A successful four-site connection has a finite union of path witnesses. On its failure, the limiting component of a is finite by the freshly read CC theorem and excludes at least one of the other three sites. Choose its finite vertex set K, a finite positive tree connecting its vertices to a, and require zero counts on its finite edge cut. This is a finite-coordinate event forcing failure in every sufficiently large outer graph. Countably many such finite witnesses exhaust the failure event almost surely. Finite-coordinate total-variation convergence, followed by increasing finite witness families for success and failure, gives convergence of the complete event probabilities. No full-array total-variation convergence or finiteness of a double current is claimed.

Fixed-site correlations also converge. Thus \(-U_{4,c}/2-c_c\) is the nonnegative limit of the finite bridging terms. At fixed Gaussian scale the product source is summable, with bounds \(c_H\le1\) and \(|U_{4,H}|\le4\); the source-restricted variances converge to the strictly positive \(V_N\). Dominated summation proves DCR24 with that fixed-source outer-limit residual. Defining the residual this way is sufficient; identifying it with an infinite double-current nonlocal event would require another argument and is explicitly avoided.

## 5. DCR25–DCR27: the fixed-coupling four-mark example

On the path from 0 to \(\ell+2\), the specified four sources force the two terminal edges odd and each of the \(\ell\) intervening edges even. The finite tree boundary constraints uniquely determine parity. Conditional counts factorize, so each even edge is positive with probability \(r=1-\operatorname{sech}\beta\), whereas odd edges are positive surely. Independent bond variables give \(G(A)=\tanh^2\beta\). Therefore \(c_H(A)=t^2r^\ell\).

An independent vacuum adds a second even count on every gap edge. The zero probability becomes \(\operatorname{sech}^2\beta\); its complement is \(t^2\). Thus \(-U_4(A)/2=t^2(t^2)^\ell\), also obtained directly from the three pairings of the four-spin moment. The ratio is exactly \((1+\operatorname{sech}\beta)^{-\ell}\).

The absence of a uniform fixed-four-mark reverse constant holds at each fixed finite positive coupling, including \(\beta_c\) on this finite path. It is not a conclusion for the intact cubic lattice. The old CO13–CO17 experiment instead enlarges two independently sourced components by two separate vacuum currents and has a linear-in-\(\ell\) extra factor. The old observation is credited and does not already prove this manuscript's different same-source counterfamily.

## 6. DCR28–DCR40: the diffuse path normalization and actual count law

For \(\beta_L=(3/4)\log L\), the independent path bond variables have negative probability \(1/(1+L^{3/2})\le L^{-3/2}\). Thus all bonds are positive except on an event of probability at most \(L^{-1/2}\), and on that event's complement \(M_L/L=\sigma_1\). This proves convergence of every fixed moment of \(M_L/L\) to the Rademacher moment.

The actual variance satisfies

\[
L^2\ge V_L\ge L^2t_L^{L-1}
\ge L^2(1-2L^{-1/2})\ge L^2/2,\qquad L\ge16.
\]

The last threshold and the use of Bernoulli's inequality are correct, including \(L=16\). Hence \(V_L/L^2\to1\), \(|X_L|\le\sqrt2\), and \(L/V_L\to0\). The proof uses \(X_L=M_L/\sqrt{V_L}\), not a substituted normalization.

Writing \(X_L-\sigma_1=(L/\sqrt{V_L})(M_L/L-\sigma_1)+(L/\sqrt{V_L}-1)\sigma_1\), the first term costs at most \(2\sqrt2 L^{-1/2}\). The bound \((1-z)^{-1/2}-1\le2z\), \(z\le1/2\), gives \(4L^{-1/2}\) for the second. This verifies DCR36's explicit constant.

For each fixed k and bounded real u, \(x^ke^{ux}\) has a uniform Lipschitz constant on \([-\sqrt2,\sqrt2]\). The coupling bound therefore gives DCR37, including every fixed MGF derivative and its uniform field dependence. Positivity \(\mathcal L_L\ge1\) allows the same statement for every fixed derivative of the log. The response denominator lower bound \(u\mathcal L_L'\ge u^2\) follows directly from the exact variance-one quadratic term and nonnegative even moments; it is uniform near positive u approaching zero.

For each ghost tuple, its physical parity set uniquely prescribes the edge parities by the cumulative source parity to the left. The factorial edge weights then factorize into normalized cosh or sinh series, exactly DCR40. This is the actual conditional single-current law; no support percolation or independent added edge is substituted.

## 7. DCR41–DCR47: complete contact upper bound, retaining every count

For an all-distinct even tuple, its spatially ordered sources alternate forced odd intervals and even separating intervals. A component with at least four physical source sites must bridge at least one entire even separating interval. Root contact implies such a component, irrespective of which tuple entry was marked. The event union in DCR41 therefore bounds it from above. Outside intervals cannot join different source pairs, and no endpoint condition is omitted.

The displayed marked factorial series can be derived without any numerical check. Since

\[
\binom j2\frac1{(j-1)!}=\frac j{2(j-2)!},
\]

putting \(k=j-2\) gives

\[
B(v)=\frac{v^2}{2}
\sum_{\substack{k\ge2\\k\ \mathrm{even}}}(k+2)\frac{v^k}{k!}
=\frac{v^3}{2}\sinh v+v^2(\cosh v-1).
\]

Its leading coefficient is \(v^4\). The subtraction of the \(J=2\) sector is essential and correct.

For repeated tuples, the union over a pair of equal formal positions has at most \(\binom j2 L^{j-1}\) possibilities. With \(G(S)\le1\), this gives DCR43, including all patterns at all \(j\ge4\). For distinct tuples, summing a candidate close spatial label pair gives

\[
\sum_{x\ne y}r_L^{|x-y|}
\le2L\sum_{d\ge1}r_L^d\le2L/s_L.
\]

The other \(j-2\) positions contribute at most \(L^{j-2}\). Thus DCR45 has coefficient two and retains the original \((j-1)!\) and \(u\mathcal L_L'\). Extending its upper sum to \(j>L\) is harmless. The decomposition into repeated and all-distinct tuples is exhaustive.

Combining the two bounds uses \(1+2/s_L\le3/s_L\). Then \(v=uL/\sqrt{V_L}\le\sqrt2u\) and the true denominator gives \(3B(\sqrt2u)/(Ls_Lu^2)\). The elementary inequalities \(\sinh z\le z\cosh z\) and \(\cosh z-1\le z^2\cosh z/2\) yield \(B(z)\le z^4\cosh z\), establishing exactly the constant \(12\cosh(\sqrt2U)\) in DCR32.

Finally \(1/(Ls_L)=(L^{-1/4}+L^{-7/4})/2\le L^{-1/4}\). This proves the full bounded-field collapse, uniformly for all \(0<u\le U\). Integration of its \(u^2\) factor proves DCR33. No late-count remainder, inverse small-field denominator or source-count truncation remains.

## 8. DCR48–DCR51: activity, half-defect and the nonvanishing OIA gap

At fixed \(u>0\), the exact full \(J=4\) probability is \(u^4EX_L^4/(6u\mathcal L_L')\). The already proved MGF convergence gives its positive limit \(u^3/(6\sinh u)\). DCR43 also makes the repeated part at that count vanish. Thus the all-distinct sector has positive limiting activity even though its contact probability goes to zero.

The full normalized ordered fourth cumulant contraction equals \(3-EX_L^4\to2\). At most \(6L^3\) ordered quadruples have a repeated coordinate, and the elementary four-moment formula gives \(|U_4|\le4\), also for repetitions. Dividing by \(V_L^2\ge L^4/4\) gives the stated \(96/L\) absolute bound. Hence the distinct contraction tends to two.

DCR8 at one fixed positive field, combined with \(q_L(u)\to0\) and \(\mathcal L_L'(u)\to\sinh u\), forces \(\mathfrak c_{L,\ne}\to0\). The exact finite identity then yields \(\mathfrak e_{L,\ne}\to1\). This establishes that the additional vacuum term can consume the entire limiting half-defect in the same diffuse source, not merely for four fixed marks.

The quotient \(P_L'(u)/u=\int_0^1P_L''(tu)\,dt\) is valid with its value one at zero. Its uniform limit \(\tanh u/u\) has a strictly positive minimum on a fixed bounded nonnegative field interval. Uniform division is therefore justified, including at zero by continuous extension. Consequently

\[
1-\frac{uP_L''(u)}{P_L'(u)}
\longrightarrow1-\frac{2u}{\sinh(2u)}.
\]

The limit is positive at every fixed \(u>0\); its value at zero is zero. This is consistent with the freshly read finite OIA16 direction, whose source and even-ghost factors have been paid. It proves strictness of that sufficient contact criterion in the counterfamily, not a reversal of OIA.

## 9. Accepted scope and the remaining original problem

All stated finite-graph identities, the original Gaussian fixed-source passages, the uniform small-field coefficient estimate, the fixed-coupling marked-path ratio and the varying-coupling diffuse same-source counterfamily pass.

The path family changes its common coupling with L and is not the prescribed critical three-dimensional nearest-neighbor model. It is not a counterexample to the original problem, does not show that its \(q_N\) vanishes, and does not exclude an original-geometry argument paying the vacuum bridging term. The fixed-coupling example concerns four prescribed marks only and is not promoted to the diffuse same-source conclusion.

The main unresolved original inputs remain a nonvanishing actual contact or another independently paid non-Gaussian response, fixed pure-power normalization, unique all-real-mesh field and mixed-moment limits, full OS/clustering, smooth separated kernels, and complete Möbius/SCT covariance of that same field. No such missing input is silently supplied by this PASS.
