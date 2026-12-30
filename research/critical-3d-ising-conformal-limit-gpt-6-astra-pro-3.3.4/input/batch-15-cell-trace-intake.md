# Batch 15 late intake: general two-terminal current trace and the cell-forest bound

2026-10-08 UTC. Intake and analytic reconstruction: boundary15. The new peer source was discovered during the publication refresh at main **def3e59209a2b214d30e7fe92f1e980481352aa0**. Both its complete canonical author manuscript and complete canonical independent review were freshly fetched by immutable blob, read in full, and matched to that exact tree. This record does not modify either unit's frozen mathematics.

The coordinating root reports that this unit's TC manuscript had already been independently developed and frozen before learning of this peer publication. Its complete fusion15 review and final v2 existed before this intake. The overlapping two-terminal reduction should consequently be described as a parallel independent derivation within these research records, with the newly read peer's broader scope explicitly credited now. No chronological or general-literature priority claim is made, and the historical TC author text is not rewritten to imply a source it had not read.

## 1. Exact inputs and present reading scope

All peer paths below are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ at the fixed main above.

| Object | Bytes / LF | Actual Git blob | SHA256 |
| --- | ---: | --- | --- |
| [TR author](https://github.com/TheorySwampland/ising-model/blob/def3e59209a2b214d30e7fe92f1e980481352aa0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/two-terminal-current-trace-and-clearing.md) | 31,790 / 298 | abd75794581275475c4b39fe74952b3bd88520b4 | 12af2273289b3acb0b8122ce2487f1015a2228876e6ddef96844d2bfb787d7e8 |
| [Complete TR review](https://github.com/TheorySwampland/ising-model/blob/def3e59209a2b214d30e7fe92f1e980481352aa0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-two-terminal-current-trace-and-clearing.md) | 36,134 / 195 | 49cf045dcd07810cf5a6ee9d656f406f0ed1011f | fdbe1098175f09d34e2a221b3ae17c666589081d108844989161c48abafc11bd |
| Own [TC v2](../work/two-terminal-cell-vacuum-loss-batch15.md), frozen local manuscript | 15,538 / 156 | bdb1fdde41286bbc1d34773984cb91d9ef5df507 | c9a0e0aabc317fdbdd31081d191263d0990fdafea8d24d338b9e1d0b73a1de92 |
| Own [complete TC review](../work/review-two-terminal-cell-vacuum-loss-batch15.md), frozen local manuscript | 13,456 / 122 | fb27454c45779c9aa8a8305e292e9fa724f956eb | 40c778689cedc8eb07330c23fd594523498e55b3f08a7b9a9a659b526a9a723f |

The author and reviewer read scopes in this intake are respectively TR lines 1–298 and review lines 1–195, including all canonical adoption/binding paragraphs; TC and its review were also fully read. The canonical TR review's older raw-prefix and reversible-map descriptions were read as historical reports. This intake did not separately fetch or replay that raw-to-canonical map.

The TR author is branch_energy_audit, with the peer root's disclosed substantive contribution on reachable complements, finite histories and scope. The complete nonauthor reviewer is frontier_intake. Those roles remain distinct. In this unit TC is by root and its complete independent review is by fusion15. Boundary15 did not participate in either TR or TC's derivation before their freezes. The present record reconstructs the current-trace and deletion interfaces and compares their scopes; it does not claim a new execution of either unit's exact checker or of KH's formal certificate generator.

## 2. The peer reduction really permits an arbitrary outside graph

TR starts with a finite loopless multigraph with finite nonnegative couplings, free boundary and zero external field. A decoration D has exactly two distinct retained ports u,v and an interior W disjoint from every other retained vertex. All its edges are separate from the outside edge set. The outside graph O on retained vertices R is arbitrary: it may contain cycles and may already contain a uv edge. Put
\[
\rho=G_D(u,v)=Z_{uv}(D)/Z_0(D),\qquad
0\le\rho<1,\qquad L=\operatorname{atanh}\rho.
\tag{CI1}
\]
Positive finite spin atoms give the strict upper bound; zero couplings and disconnected ports are allowed. Replace D by one new uv edge of coupling L, keeping any old outside uv edge separate for now.

Fix both entire outside integer-current records m1,m2. For a globally sourceless color, its boundary contributed to D can only be empty or {u,v}; write its indicator as epsilon1 or epsilon2. The inside sums for that color are Z0(D) times rho to that indicator. The new edge's even/odd sums are cosh L and sinh L, with the same ratio rho. Thus the ratio of original-decoration to effective-edge weight is the same constant Z0(D)/cosh L on every positive-weight outside fiber. This proves equality of the normalized joint law of the two complete outside integer records, not only their parities.

Let eta say that the total positive support inside the cell connects its ports. If either color has boundary {u,v}, parity in each finite connected component forces that color to join the two ports, so eta=1. In the empty/empty fiber, the cell has two independent original vacuum currents. The finite switching identity gives its connection probability rho squared. The same new-edge calculation has both counts zero with probability sech squared L in the even/even fiber. Consequently
\[
P(\eta=1\mid\epsilon_1,\epsilon_2)
=\begin{cases}
\rho^2,&(\epsilon_1,\epsilon_2)=(0,0),\\
1,&\text{otherwise, on a positive-weight fiber}.
\end{cases}
\tag{CI2}
\]
These are statements of the original integer-current law with every count summed, without truncation. Since the cell contains no other retained vertex, eta is its only possible effect on the retained component partition. Interior components touching one or neither port create no additional retained connection. Thus TR preserves the complete retained partition and the two untouched outside records simultaneously.

The separate spin calculation integrates the cell to a positive multiple of exp(L sigma_u sigma_v). It proves the entire retained spin marginal is the effective graph's marginal. That spin statement alone would not imply the current partition or the clearing observables; CI2 is an essential additional assertion.

## 3. The two-color parity/support description on an arbitrary quotient

The preceding result can be iterated over finitely many edge-disjoint passive two-terminal cells, meeting only at their retained junctions. Let K be their finite quotient multigraph. K need not be a forest. Any pre-existing edge between retained vertices is a one-edge cell, and parallel edges are kept separate. Single-terminal zero-field decorations contribute constants. For each cell e let rho_e be its own terminal correlation, and let epsilon_e^a be the boundary bit of the restriction of color a to that cell.

At every junction the incident boundary bits have even sum. Conversely any two bit arrays with that property admit exactly the corresponding product of cell boundary sectors. Thus, writing
\(I_0(K;\rho)=\sum_{\partial\epsilon=\varnothing}\prod_e\rho_e^{\epsilon_e}\), the exact joint coarse parity law is
\[
P(\epsilon^1,\epsilon^2)
=I_0(K;\rho)^{-2}
\mathbf1_{\{\partial\epsilon^1=\partial\epsilon^2=\varnothing\}}
\prod_e\rho_e^{\epsilon_e^1+\epsilon_e^2}.
\tag{CI3}
\]
Common cell partition factors cancel. A zero rho permits only zero bits on that edge; no zero-weight conditional sector is used.

Conditional on these two arrays, the cell currents are independent across cells with their stated color boundaries. Their total-positive port-connection bits eta_e are therefore independent conditionally: eta_e=1 if either color bit is one, and eta_e is Bernoulli(rho_e squared) in the 00 sector. This is exactly the coarse parity and positive-support law of two original vacuum currents on the quotient with couplings atanh(rho_e). It is a direct multi-cell consequence of the peer's more general one-cell theorem and its factorized proof, rather than a new forest-only identification.

The parity variables in CI3 are the cell boundary bits. They are not the entire internal odd-edge records. TR explicitly does not preserve an individual original color's odd connectivity inside a cell: a vacuum current carrying one unit around a positive-coupling cycle can join the two ports through odd edges while still having boundary bit zero. The corresponding effective edge has even count in that sector. This distinction is directly relevant to any attempted reuse for the native stopped odd cores.

If K is a forest, its only even edge subset is empty. Then both arrays in CI3 vanish, and eta_e become unconditionally independent Bernoulli(rho_e squared), precisely TC7. If K has cycles, CI3 can charge a nonempty even cycle. Dropping those sectors and replacing the law by unconditionally independent squared-tangent bonds is invalid. Thus the general trace theorem extends beyond forests, while the simple independent-bond representation used by TC does not.

## 4. Actual complete-component deletion commutes without a forest assumption

The closure argument in TR also applies on a cyclic quotient. Query a retained root z and delete its complete positive-union component C, including the physical root if it is isolated. For each cell there are exactly the following possibilities.

* If both ports survive, C cannot have visited a cell-interior vertex: a path from its retained root into that cell would first pass through a port, which would then belong to C. The original cell remains intact relative to the current starting domain, with its same effective coupling.
* If exactly one port survives, the actual surviving interior may be only a complicated induced subset of the original cell. Every surviving piece touches the retained graph through at most that one port. Zero-field spin flip makes its integrated weight independent of the surviving spin. A sourceless current can contribute no nonempty boundary at only one port. It contributes a constant and cannot join two retained vertices.
* If neither port survives, all remaining pieces are disconnected from retained vertices and contribute only constants when their source and query weights vanish.

None of these arguments invokes a unique path on K. On the actual induced complement, the effective graph is therefore exactly the original effective quotient induced on the surviving retained set, with unchanged couplings on its surviving edges. It is not an operation that deletes all cell interiors by fiat.

Fresh-complement sampling is also exact. Every edge crossing from a complete current component to its complement has both counts zero. Factorial weights then leave two independent original vacuum currents on that actual induced complement, whether one conditions on the full component record or sums it conditional on its vertex set. Together with the three cases, this gives the peer's kernel intertwining on every reachable state. Repeated finite exterior queries preserve the whole projected deletion history. Fixed finite nonnegative query rates on retained vertices and zero rates in cell interiors also preserve the finite clock history. No infinite-volume clock process is supplied.

Two qualifications are necessary. First, if an arbitrary induced subdomain removes interior cell vertices before this process starts while retaining both ports, its effective correlation can change. One must first compute the cell correlation in that actual initial subdomain, as TC5 does, and only then use the unchanged-coupling assertion along its subsequent complete deletions. Second, merging an old outside uv edge and the new effective edge preserves the sum of their integer counts by factorial convolution, but not the separate old outside record. The literal outside-record equality is before that optional merge.

The current trace itself does not depend on source coefficients. Equality of the source observables V, Gamma, Psi and B requires that source coefficients vanish in every eliminated cell interior. Equality of projected query or clock histories requires zero query rates there as well. A nonzero interior source is an observable being removed; a nonzero interior clock can select a component at a rate not determined by its retained trace. Neither can be discarded under this theorem. A strictly positive critical Gaussian source therefore does not automatically meet these hypotheses.

## 5. What TC still adds beyond the broader trace reduction

The exact reduction and the sign/domain estimates are different assertions. On an arbitrary quotient K, TR identifies the retained current law with the original double-vacuum law of an effective Ising graph; it does not make that general graph's clearing problem solved.

| Issue | Newly read peer TR | This unit's frozen TC |
| --- | --- | --- |
| Outside or quotient architecture for exact reduction | Arbitrary finite outside graph; cycles and parallel edges allowed | Forest quotient, arbitrary cycles and parallel edges inside cells |
| Preserved current information | Both untouched outside integer records, plus total-positive retained partition; CI3 gives the multi-cell coarse description | Independent cell vacuum currents and independent squared-tangent quotient bonds |
| Actual surviving-domain and finite-history reduction | Proved for arbitrary outside graph, with passive interiors and exterior queries | Proved and used inside the forest class |
| Source and coupling freedom for the forest loss estimate | No general Gamma domain monotonicity asserted | Arbitrarily many nonnegative junction sources and arbitrary finite nonnegative cell couplings |
| Quantitative averaged loss bound | General exact reduction; a separate KH-based uniform-two-hub positivity extension | Coefficientwise induced-domain Gamma comparison and the stronger bubble-weighted bound below |

In particular TC3–TC4 prove within its class
\[
\Gamma_z^A\le\Gamma_z^H\quad\text{coefficientwise},\qquad
\mathfrak B_f(A)\ge
\sum_{z,w}f_zf_wG_A(z,w)^2\Gamma_z^A
\ge\sum_zf_z^2\Gamma_z^A\ge\sum_zf_z^6.
\tag{CI4}
\]
The mechanism is specific: on a forest the variance loss is a sum over unique source-pair paths, with nonnegative coefficient equal to the product of path tangents times the indicator that the deleted root cluster meets that path. Common-uniform coupling of the squared-tangent bonds compares these coefficients under induced-domain restriction. Squaring preserves their order. Averaging the deleted roots then supplies the bubble factor in CI4.

Those steps are not consequences of CI3 on a graph with a bypass. TC11–TC12 already record a positive-weight singleton deletion on a four-cycle for which the pathwise variance loss decreases when a bypass is added. This defeats copying the forest's pointwise proof to all quotient graphs, while neither disproving averaged Gamma monotonicity nor general B positivity. Taking every edge of that example as a trivial two-terminal cell makes its general TR trace reduction valid but does not repair the missing monotonicity. This is a useful precise boundary between the two results.

## 6. Other peer consequences, with their algebraic adoption scope kept explicit

The complete TR manuscript additionally extends the published 3.3.3 KH positivity certificate to a uniform two-hub source-leaf graph with an arbitrary finite nonnegative direct hub edge, and hence any passive two-terminal decoration between the hubs. Hub source/query weights stay zero, each active leaf has equal finite spoke coupling J to both hubs, and nonnegative leaf weights may be unequal. With c=cosh(2J) and a hub coupling L, the new parameter is x=exp(2L)c to the number of leaves. The existing KH identities are formal rational identities in independent c,x on c>1,x>=1, so the application is not extrapolation from values x=c to the number of leaves.

The new direct-edge partition is Z0(2,n)=(exp(L)c^n+exp(-L))/2. Its both-hub component activity has a separate zero-leaf value sinh squared L; for s>=1 it is [exp(2L)(c squared minus 1)^s minus 2(c minus 1)^s]/4. I independently checked these finite spin sums, their binomial inversion, the one-hub and two-hub normalized subset weights, and the descendant/source-label accounting in TR17–TR19. The signed algebraic component decomposition must retain its negative term. The exceptional zero-leaf component is harmless only because both hub source/query weights are zero.

This intake did not newly read or replay the complete KH symbolic generator or its eleven large exact certificate arrays. Their formal identities are an explicitly adopted upstream input reported in both completely read TR sources, whose own authors/reviewer record complete certificate reading but no new execution. The present record therefore does not offer a new independent computational certificate for that positivity extension. Nor does the KH-based family imply TC's arbitrary-coupling forest estimate or its stronger bubble factor; the sign results have different scopes.

TR20 exactly removes passive nonuniform two-spoke leaves by adding their effective hub couplings, reducing a specified sixth-degree source coefficient to at most six active labels plus the two hubs. It proves no sign for arbitrary nonuniform active spokes or positive hub weights. The reported 47 symmetry types, 36 involving a positive hub exponent, keep those missing terms explicit.

TR21–TR23 also give elementary general finite-graph coefficient restrictions. A realized complete-deletion variance loss has nonnegative quadratic source coefficients by two-point GKS. Its square and each Psi therefore have nonnegative coefficients. In the negative part of a sixth-degree B coefficient, the deleted query label can only have exponent one: its outer query contributes one factor and the remaining-domain polynomial has no such label. Thus patterns 6,42,33,222 are nonnegative on every finite graph, while patterns with exponent-one labels remain outside this conclusion. The pure-six coefficient is one. These assertions and deterministic-disconnected-domain additivity were reconstructed directly; neither is a general B sign theorem.

## 7. Consequence for the research direction and provenance

The peer advance removes an unnecessary forest restriction from the exact current-trace/deletion reduction. The residual challenge is then located on the effective quotient: if it has cycles, its two-color even parity sectors remain, and no current association or averaged vacuum-loss bound has appeared merely through the reduction. The source/query support restriction must be verified before using any of these exact equalities on an NS remainder or collision-conditioned cloud. No such reduction for the original positive critical Gaussian source is proved here.

TC's additional coefficientwise Gamma comparison and bubble-weighted B lower bound remain valid finite-class progress. They do not yield a uniform normalized Binder amplitude: even an edgeless forest with m unit sources has V=m and B=m, hence B/V cubed tends to zero. Neither the new peer exact reduction nor CI4 supplies the original critical average, full-mesh limit or non-Gaussian conformal law.

All current and deletion statements reconstructed in §§2–5 retain finite volume, zero field, actual factorial weights, full positive components, physical isolated roots, and true induced remainders. There was no numerical search, current-count truncation, checker replay, or new primary-literature claim in this intake. Only this new input record and scratch provenance are written. The exact read identities, original cached bodies and comparison roles are retained in the companion batch-15 source ledger for later integration.
