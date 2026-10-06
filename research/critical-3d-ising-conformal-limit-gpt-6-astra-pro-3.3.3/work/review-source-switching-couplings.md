# Independent review: local source switching and remote even sources

Reviewed 2026-10-06 by the root researcher. The finite constructions, the infinite critical passages, and the exact checks were read independently and the checker was rerun with `uv run --offline python code/check_source_switching_couplings.py --output output/source-switching-checks.json`.

| Artifact | Reviewed SHA256 |
|---|---|
| [parity-discrepancy-source-coupling.md](parity-discrepancy-source-coupling.md) | `529d33a3a323f2da595dac711bb90bcb325af4c800dafb5540754df7198ddc01` |
| [multiple-remote-source-records.md](multiple-remote-source-records.md) | `11432a3e8edbbd4b4f7026c74080ee67581e94ca99f18f622344a08361202662` |
| [check_source_switching_couplings.py](../code/check_source_switching_couplings.py) | `c88d6369e11640015256e305258507fda18a8858045e02c2011c9aa98a7e4947` |
| [source-switching-checks.json](../output/source-switching-checks.json) | `3a19585447f5518515163afc266cba510ee977ebf956529f4964e4b5944ce262` |

**Disposition: passed, with the stated limitations.** The two-current path switch is the standard mechanism behind the switching lemma. The useful additions are the explicit exterior coupling, the exact remaining conditioning, the bounded signed transport expression, and the quantitative extension of the rooted-record estimate to any finite even source set. No quantitative common-source exterior mixing or conformal cancellation is proved.

## 1. Two path constructions and their marginals

For the parity construction, the chosen path is a function only of the unchanged parity difference. Opposite edge parities make swapping the two integer counts toggle both source sets by the path boundary. Product weights are unchanged. Applying the same map again restores the original pair, including its path. Thus the two ordered sector laws are exchanged exactly. Counts of the coupled first configurations coincide off that path; no agreement of the originally independent currents off the path is presumed.

The stronger construction uses a path from the positive support of the unchanged total current. The donor probability is the current's count divided by the total count. On each edge the detailed-balance identity includes the factorials and the reverse donor count. Multiplication is justified because path edges are distinct and their donor choices are independent given the original counts. Reverse row sums are one. This proves the desired product-law marginal, rather than merely a source-parity match.

The choice of path must depend only on the total current, and can prefer a path within the prescribed window. On that event the complete exterior counts, including crossing edges, agree. The total-variation convention is the supremum of event differences, so there is no extra factor two. A color-dependent path choice has not been justified and is correctly excluded.

## 2. Infinite volume and the conditional total-current law

For fixed finite sources in the critical free model, the union components are almost surely finite, using the critical input already localized in the annealed proof. For a fixed candidate component its internal connectivity and zero crossing edges are local conditions. The transition probabilities are bounded functions of finitely many counts there. Finite switching therefore passes through free-box exhaustion on that event. Summing over finite candidate components proves equality of cylinder laws; measure extension then gives a coupling of whole configurations and the full exterior TV bound. This avoids an unproved continuity statement for a nonlocal component map.

At fixed total current the binary incidence map on labelled copies has rank \(|V|-c(N)\), counting isolated vertices as components. Feasible color fibers have the same cardinality. The normalization of the resulting identity is
\[
P^{\varnothing,D}(\mathcal F_A)=g_Ag_{A'}/g_D,
\qquad D=A\triangle A'.
\]
For \(A=ur\), \(A'=vr\), the event is exactly that the common source \(r\) belongs to the component containing \(u,v\). The Radon--Nikodym density is the indicator of that event divided by \(G_{ru}G_{rv}/G_{uv}\). The denominator has not disappeared.

The parity calculation correctly gives weights \(t_e\) on parity-difference edges and \(t_e^{2\eta_e}\) elsewhere. Its finite hard-connection spin interpretation follows by taking the edge parameters on the difference graph to one and cancelling common partition factors. Projection of the total-current identity identifies this ratio with the conditional feasibility probability. Only that conditional-expectation interpretation is passed to infinite volume; an infinite hard-contracted partition product is not assumed.

## 3. What the native IIC comparison proves

The root reopened [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 3.1, equation (3.1), and the stated source configuration. The product local limit allows the same escaping endpoint in two independent currents. A fixed-box connection failure is local. For a fixed smaller box \(L\), its probability bounds every larger-box failure; full local convergence makes the supremum over escaping endpoints tend to the native IIC probability. Letting \(L\) grow proves the exact limit of the displayed \(\Theta_R\).

The right side concerns two native currents only. It is not an intersection statement about currents augmented by extra vacuum copies. Almost sure native-root connection would be sufficient for this coupling's qualitative exterior mixing, but is not necessary for marginal mixing itself. The higher-dimensional comparison is consistent with Panis Theorem 2.4 and Theorems 1.3--1.4: there the susceptibility amplitude is finite and positive, yielding a positive native nonconnection probability despite qualitative mixing. The three-dimensional probability and any needed rate are left unresolved.

## 4. The signed pivotal formula

The third current is independent of the switching pair. Anchoring the event at the unchanged source \(r\) makes the same connection indicator valid before and after transport. The transformed first marginal is exactly the moved-source law, so the expectation of its bounded indicator difference is the required four-source response.

For a path edge, the first current's support can be added only from count zero, with donor probability one; it can be removed only from count one, with donor probability \(1/N_e\). A positive third-current count prevents either change of union support. This verifies both the sign and the denominator in the coefficient
\[
\mathbf1_{\{n_3(e)=0\}}
\left(\mathbf1_{\{n_1(e)=0\}}-
\frac{\mathbf1_{\{n_1(e)=1\}}}{N_e}\right).
\]
The pivotal event is evaluated with that edge removed and after the earlier path updates. Its conditional probability is independent of the current edge's donor choice. Finite telescoping is exact even though intermediate source constraints change. The entire conditional signed sum is in \([-1,1]\), because it equals the conditional expectation of an indicator difference. This is the object integrated in infinite volume. There is no assertion of absolute summability over all lattice edges or an integrable path length.

The exact nonzero value \(1/4\) in the checker is a conditional-color-fiber witness at fixed total current and fixed admissible third current. It disproves automatic cancellation within that conditional fiber. It is not asserted to equal the full three-current Gibbs expectation.

## 5. Arbitrary finite even remote sources

For \(z\notin B\), pair switching gives the connection formula with \(g_{(B\setminus\{s\})\cup\{z\}}/g_B\). Every source-hit component contains at least two sources of \(B\), yielding the factor one half before the ordered sum. Applying the recursive pairing inequality to the remaining odd list with \(z\) adjoined then gives precisely the unordered pair weights
\[
\omega_{st}(B)=G_{st}g_{B\setminus\{s,t\}}/g_B
=P^{\varnothing,B}(s\leftrightarrow t)\in[0,1].
\]
Neither the half factor nor these weights can be silently dropped before the corresponding step. Their values and all four stages of the bound were checked exactly on finite graphs.

Exchanging the two currents outside the union of all source components preserves both source sectors. On avoidance of the root set, zero crossing edges make the entire single-current records agree, including counts and incident zero edges. The fixed-component infinite passage works for every finite \(B\). Combining with the independently reviewed uniform bridge estimate yields the stated \(|S|\binom{|B|}{2}m^{-\kappa}\) bound. First entry into a ball replaces the root count by its boundary order \(r^2\). Growing cardinalities are permitted only through the explicit budget; no pairwise separation among remote sources is needed. An additional independent current can cross that zero boundary and is correctly outside this record theorem.

## 6. Exact-check scope

The root rerun passed all assertions. The checker uses the inherited support categories zero, positive even, and odd with analytic weights \(1,\cosh J-1,\sinh J\). Thus its current probabilities sum all integer counts. Given each parity vector, individual counts have the same independent parity-conditioned law for every source sector; the parity-TV comparison consequently covers complete exterior counts. The labelled fixed-total experiments are exact conditional fibers, not a count cutoff.

The report includes 102 total support/parity states, four parity-difference states, three observation windows, three labelled-fiber examples, 96 recursive-pairing tests, and weighted hit bounds for two four-source sets. A positive even-count shortcut distinguishes the stronger coupling from the parity construction. The attached-cycle example separates exterior agreement from disagreement in unrelated independent vacuum loops. None of these finite checks supplies a critical asymptotic, a native-IIC intersection theorem, or a conformal Ward identity.
