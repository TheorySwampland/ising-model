# Independent review of the folded-domain source weights and record obstruction

Date: 2026-10-06. Reviewer: peer_capacity_refresh. Reviewed author: reflected_multipoint.

**Verdict:** the frozen manuscript's finite positive representation, common vacuum record law, and tree-arm counterexample to a pointwise bound are correct under the stated assumptions. I found no material mathematical error. The counterexample concerns the integrand of the proposed average; the full matching-reflection inequality remains unproved by this argument. The additional consequence in §7 below locates all potentially negative records among those containing an odd number of at least three ports.

## 1. Frozen artifact, actual reading, and attribution

The reviewed artifact is [dobrushin-folded-domain-source-weights.md](dobrushin-folded-domain-source-weights.md). Its bytes were independently hashed during this review.

| Artifact | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| Reviewed folded-domain manuscript | 17811 | 3f647eda9ca437db0c03e742ace8d13d83e504a0a92af21546b268a9bd6d4239 | f6e4b2de0ac3551aa94bf2c78d86015f0beff567 |
| Context: matching-reflection-induction-residual.md | 10377 | a71082781a9f94e3d71b733edc9c5a93e30ed1be778613197858f4bf1e645f50 | 7d99083af47ef9830c28001b9d2f90dd759dec52 |

I read the complete reviewed manuscript, §§1–8 and equations (1)–(17). In the contextual [matching-reflection-induction-residual.md](matching-reflection-induction-residual.md), I checked the definitions and target in §1 and the two-pin restatement in §3, equations (11)–(12). This is not a full review of that other manuscript's bridge induction or remaining sections.

I independently opened and read the primary HTML [Aizenman, *Geometric analysis of Ising models, part III*, arXiv:2509.02850v3](https://arxiv.org/html/2509.02850v3), specifically Appendix D, including Lemma D.3 and its proof; Appendix E; Appendix F, including Theorem F.2 and the full proof (F.8)–(F.10); and the supporting mixed-boundary expansions in §7.4. This describes a section-level reading of the primary, not a claim to have reviewed all 53 PDF pages. The finite computations below were checked directly against the current weights and spin conditioning.

The earlier literature audit by this reviewer is a separate contribution. Its existence is not counted as an additional independent review of the present proof. The root reviewer suggested the record-sign localization in §7; I independently verified it from the frozen formula.

This manuscript has no checker or numerical report. I ran no Ising enumeration, current sampler, or checker. The shell operation only read text and computed artifact hashes. No frozen manuscript, other researcher's file, or Git history was modified.

## 2. Hypotheses, subdivision, and fixed folded totals

The finite graph has a reflection-invariant zero-field ferromagnetic pair interaction with finite couplings. Its vertex partition is \(V=V_+\sqcup H\sqcup V_-\), reflection fixes \(H\), and no edge joins the strict halves directly. Both pins are strict: \(u\in V_+\) and \(u'=\theta u\in V_-\). The ports form a distinct odd set \(P\subset V_+\setminus\{u\}\).

These assumptions suffice for the finite identities; neither a critical temperature nor translation invariance is used. All-zero current weight is positive, and every finite spin configuration has positive Gibbs weight. In particular, the two-pin conditioning and its denominator are well defined, even when some couplings vanish or the graph is disconnected.

### Matching-edge subdivision

For a matching edge with \(J\ge0\), choose finite \(L\ge0\) by \(\tanh^2 L=\tanh J\). The identity \(\cosh(2L)=e^{2J}\) follows immediately. For opposite endpoint spins, both sides of manuscript (2) equal one; for equal spins, both equal \(e^{2J}\). Thus normalized summation over the auxiliary spin gives exactly \(e^J e^{J\sigma_x\sigma_{\theta x}}\).

The multiplicative constants cancel from all original-spin moments. Every cut matching edge can therefore be subdivided while preserving the original marginal and producing a fixed-vertex separator. The auxiliary spins remain free. This step creates no plus condition on the plane. At \(J=0\), \(L=0\), so the same identity covers zero matching couplings without a limit.

### Folded switching

For \(\widehat n=n+\theta n=m\), choose a path in the positive half from \(u\) to its first hit of \(H\), using only positive folded counts. Such a path exists on the folded-hit event and can be selected from \(m\) alone.

For a nonfixed edge pair \(e,\theta e\), put \(a=n_e\), \(b=n_{\theta e}\), and \(a+b=m_e\). Its weight is

\[
\frac{J_e^{a+b}}{a!\,b!}
=\frac{J_e^{m_e}}{m_e!}\binom{m_e}{a}.
\]

After labeling the \(m_e\) strands, each coloring has the same prefactor. Exchanging the two colors along one selected strand of each path edge is therefore an involution preserving the total weighted sum. It toggles the physical source parity at \(u\) and \(u'\). At the endpoint in \(H\), both incident physical half contributions toggle, so the total parity there is unchanged. All other source parities are unchanged.

An edge wholly contained in \(H\) has \(m_e=2n_e\) under the manuscript's full doubled convention. Its original count stays fixed. No second independently chosen plane current enters the argument. This detail makes the finite proof consistent even when the separator has its own edges.

The resulting fixed-total sector equality is precisely the operation needed for manuscript (4). The primary analogue is Lemma D.3, equations (D.5)–(D.8), whose folded-hit restriction is retained here. The direct verification above also specifies the fixed-plane count convention.

## 3. The two source differences and their common denominator

A finite current with source set \(\{u,u'\}\) has an ordinary path between those sources. It crosses \(H\), so its folded total is in the hit event.

For sources \(\{u'\}\cup P\), the ordinary component of \(u'\) contains an even number of sources. It therefore contains at least one port in the opposite strict half. Its path to that port crosses \(H\). Reflection invariance of the folded total then gives a folded path from \(u\) to \(H\) as well. This last reflection explains why the event can consistently be written with root \(u\), even though this sector has source \(u'\).

Consequently, the entire opposite-source sector is paired with the hit part of the same-side sector. The complementary sums are exactly

\[
Z_0-Z_{uu'}=\sum_{\partial n=0}w(n)\mathbf 1_{\mathcal N},
\qquad
Z_{uP}-Z_{u'P}=\sum_{\partial n=uP}w(n)\mathbf 1_{\mathcal N},
\]

where \(\mathcal N=\{u\not\leftrightarrow H\text{ in }\widehat n\}\). There is one physical current in each sum.

Separately, expanding the two pin indicators in the zero-field spin law gives

\[
\mathbb P(\sigma_u=+1,\sigma_{u'}=-1)=\frac{1-G_{uu'}}4,
\]

\[
\mathbb E[\sigma_P\mathbf 1_{\{\sigma_u=+1,\sigma_{u'}=-1\}}]
=\frac{g_{uP}-g_{u'P}}4.
\]

The two other terms in the numerator vanish by global spin-flip symmetry because \(P\) is odd and avoids both pins. Division gives manuscript (5), and cancellation of \(Z_0\) gives the exact normalization

\[
\langle\sigma_P\rangle_{+-}
=\frac{\sum_{\partial n=uP}w(n)\mathbf 1_{\mathcal N}}
{Z_0-Z_{uu'}}.
\tag{R1}
\]

The denominator is strictly positive. For example, the all-zero current contributes to its no-hit representation. Hence the positive expression also proves \(g_{uP}\ge g_{u'P}\) for the stated same-side source placement.

The distinctions between \(Z_0-Z_{uu'}\), \(Z_0^2\), and a source-normalized two-current partition function matter here. The manuscript uses the first throughout and introduces neither of the others.

## 4. Exact component records and source weights

On \(\mathcal N\), the folded root component \(C\) lies wholly in \(V_+\). Its reflection is disjoint, and the induced complement \(D_C=G[V\setminus(C\cup\theta C)]\) contains \(H\).

The exact component record forces all folded counts crossing \(C\) to be zero. Since the two original contributions are nonnegative, both are zero individually. The corresponding reflected crossing edges vanish as well. Thus the original current is reconstructed uniquely from its restriction to \(C\), the reflected restriction from \(\theta C\), and its restriction to \(D_C\).

For \(S=P\cap C\), these three restrictions have the following sources:

| Sector | First restriction on \(C\) | Reflected restriction from \(\theta C\) | Restriction on \(D_C\) |
| --- | --- | --- | --- |
| Vacuum denominator | \(\varnothing\) | \(\varnothing\) | \(\varnothing\) |
| Numerator with sources \(uP\) | \(\{u\}\cup S\) | \(\varnothing\) | \(P\setminus S\) |

All ports are in the positive half, so there is no port source in the second column of currents. Connectivity of the union of the two inside restrictions is exactly the condition defining \(\mathcal B_C\). The remaining current on \(D_C\) is unconstrained apart from its displayed sources; it cannot reconnect to the root across a crossing edge whose count is zero.

The record weights are therefore

\[
\mathcal B_C(\varnothing)Z_0(D_C)
\quad\text{and}\quad
\mathcal B_C(\{u\}\cup S)Z_{P\setminus S}(D_C).
\tag{R2}
\]

There are no omitted crossing factors: each zero-count edge contributes one. Reflection invariance supplies the equal couplings for the two inside restrictions. This proves the factorization in manuscript (9).

Every contributing connected record has \(\mathcal B_C(\varnothing)>0\). To check this without assuming strictly positive couplings everywhere, take a spanning tree in the record's positive-coupling support, assign count two to its edges in the first restriction and zero in the second. Every degree is even and the union is connected. The singleton record uses the stated trivial-connectivity convention.

It follows that

\[
\rho_u(C)=\frac{\mathcal B_C(\varnothing)Z_0(D_C)}{Z_0-Z_{uu'}},
\qquad
R_C(A)=\frac{\mathcal B_C(A)}{\mathcal B_C(\varnothing)}
\]

are well defined on all records of positive weight. The first is a probability law independent of the ports. Dividing the second weight in (R2) by the first gives exactly

\[
\langle\sigma_P\rangle_{+-}
=\mathbb E_{\rho_u}\!\left[
R_C(\{u\}\cup(P\cap C))\,g_{P\setminus C}^{D_C}
\right].
\tag{R3}
\]

If \(|S|\) is even, then \(\{u\}\cup S\) is odd and its current weight vanishes. If \(|S|\) is odd, the remaining source set \(P\setminus S\) is even. Thus the parity restrictions are consistent on every term, including records of zero numerator weight.

For a singleton port \(p\), only records containing \(p\) survive, and the exterior moment is \(g_\varnothing=1\). This yields manuscript (12) with the same \(\rho_u\). No change of record law between singleton and odd-product observables is required.

## 5. The reflected target and the scope of the primary domain formula

Write \(h_p=g_{P\setminus\{p\}}^G\) in the unconditioned graph. From the checked two-pin formula,

\[
D(u;P)-D(u';P)
=(1-G_{uu'})\,\mathbb E_{\rho_u} B_P(C),
\]

\[
B_P(C):=
\sum_{p\in P\cap C}h_pR_C(\{u,p\})
-R_C(\{u\}\cup(P\cap C))g_{P\setminus C}^{D_C}.
\tag{R4}
\]

This agrees with manuscript (13) and the contextual note's two-pin identity. The full-graph spectator \(h_p\) is essential; replacing it with a two-pin conditional moment would change the proposed inequality.

The relevant primary-source boundary is precise. In Aizenman's Theorem F.2, equation (F.6), the target is on the reflection plane. The surviving domain contains that plane; (F.9)–(F.10) then leave the exterior source conditions unchanged. The plus condition comes from the original boundary portion in the plane, as specified by (F.1) and §7.4. Interior plane spins are still summed.

In the present two-pin system, reflection followed by global spin flip preserves the conditioned law. Every odd product of plane spins changes sign, and hence has expectation zero. The subdivision spins therefore do not supply the plane magnetization used in the Dobrushin setting. Direct conditional summation also gives

\[
\mathbb E[\zeta\mid\sigma_x,\sigma_{\theta x}]
=\tanh\!\big(L(\sigma_x+\sigma_{\theta x})\big)
=\frac{\tanh(2L)}2(\sigma_x+\sigma_{\theta x}),
\]

as in manuscript (17).

For the actual off-plane ports, every nonzero term of (R3) has odd, nonempty \(P\cap C\). Some port sources are consequently in the deleted root component, and their weight changes by \(R_C\). This factor is not the spin correlation of the ordinary induced graph \(G[C]\), and no positive-field hypothesis for an ordinary Ising law has been established for it.

## 6. Independent all-counts tree calculation and lattice admissibility

Take the stated induced three-arm tree with arms of length \(m\), root \(u\), endpoints \(a,b,c\), and common finite \(J>0\). Let \(s=\sinh J\), \(c_0=\cosh J\), and \(t=\tanh J\).

On a tree, cutting an edge determines its current parity from the number of sources on either side. Both vacuum currents are even on every edge. To connect their union through every tree edge, their counts cannot both be zero. The exact sum of their edge weights is \(c_0^2-1=s^2\). A source-odd edge in the first current has weight sum \(s\), while the source-even second current has weight sum \(c_0\); their product is \(s c_0\), with connectivity automatic.

No multiplicity cutoff appears. Multiplying these exact edge sums gives

\[
\mathcal B_C(0)=(s^2)^{3m},
\qquad
\mathcal B_C(uabc)=(s c_0)^{3m},
\]

\[
\mathcal B_C(up)=(s c_0)^m(s^2)^{2m}.
\]

Consequently \(R_C(uabc)=t^{-3m}\) and \(R_C(up)=t^{-m}>1\). These are the manuscript's ratios (15).

For the proposed internal inequality (14?), the remaining two tree endpoints have ordinary correlation \(t^{2m}\). Its right side is \(3t^m\), so it fails exactly when \(t^{4m}<1/3\).

For the true bracket (R4), all three ports lie in \(C\), the exterior moment is one, and \(0\le h_p\le1\). Hence

\[
B_P(C)\le3t^{-m}-t^{-3m}<0
\qquad\text{if }t^{2m}<\frac13.
\tag{R5}
\]

The condition for this stronger conclusion is correctly distinguished from the condition for (14?). At every finite positive \(J\), \(t<1\), and a sufficiently long integer arm length satisfies both.

The lattice embedding also checks directly. With \(\theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\) and \(u=(1,0,0)\), use the positive \(e_1,e_2,e_3\) arms. Two vertices on different arms at respective positive distances \(i,j\) have lattice distance \(i+j\ge2\). Thus there are no extra nearest-neighbor edges between the arms. The induced graph is exactly the required tree.

A sufficiently large symmetric finite box contains this tree and its reflected copy. Matching-edge subdivision changes no internal arm coupling. Assigning count two on every arm edge and zero everywhere else produces a vacuum current whose folded root component is exactly \(C\). Its weight is positive, so \(\rho_u(C)>0\). Assigning count one on every arm edge gives the required four-source numerator record. Extra edges in the ambient box have count zero in these explicit records and create no obstruction.

The construction therefore works at the actual finite positive nearest-neighbor critical coupling, with sufficiently large \(m\), without a numerical estimate of that coupling. This is a finite-volume record statement. It asserts neither a negative complete expectation nor a positive lower bound on the record probability uniform in volume or arm length.

## 7. Additional checked localization of potentially negative records

The root reviewer suggested the following consequence of manuscript (13). It follows directly from the checked source parity and domain comparison.

Put \(S=P\cap C\). If \(S=\varnothing\), then \(B_P(C)=0\). If \(S\) is any other even set, the second term in (R4) vanishes because \(R_C(\{u\}\cup S)=0\), while every term in the first sum is nonnegative.

If \(S=\{p\}\), the bracket is

\[
B_P(C)=R_C(\{u,p\})
\left[g_{P\setminus\{p\}}^G-g_{P\setminus\{p\}}^{D_C}\right]\ge0.
\tag{R6}
\]

All remaining ports are in \(D_C\), so the domain comparison is applicable. One can obtain its sign by setting to zero every coupling outside the induced graph \(D_C\), then increasing those couplings to their original values. The derivative of a spin moment along an edge \(xy\) is \(g_{A\triangle\{x,y\}}-g_A G_{xy}\ge0\), the zero-field GKS inequality. At zero couplings outside \(D_C\), the unused spins factor out. For the lattice formulation, the precise primary statements are Propositions 2.2–2.3 of [van Engelenburg–Garban–Panis–Severo, *One-arm exponents of the high-dimensional Ising model*, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2).

The same argument holds on an arbitrary finite ferromagnetic graph: the current switching identity expresses \(Z_A Z_{\{x,y\}}\) as a sub-sum of \(Z_{A\triangle\{x,y\}}Z_0\), giving the displayed derivative sign without a lattice assumption.

Thus

\[
B_P(C)<0
\quad\Longrightarrow\quad
|P\cap C|\in\{3,5,7,\ldots\}.
\tag{R7}
\]

For three ports, every potentially negative contribution has all three ports in the folded root component. This includes exactly the tree records above. For one port, the bracket vanishes on every record, as the original target requires.

This localization does not control the expectation over the remaining multiport records. Their weights include the potentially large factors \(R_C\). Small vacuum record probability alone supplies no bound on their source-weighted negative contribution.

## 8. Accepted conclusions and remaining mathematical target

The manuscript establishes the common-measure formula (R3), the exact reflected defect identity (R4), and a strict positive-probability counterexample (R5) to the pointwise proof strategy. The derivations account for the finite source constraints, the folded separator, all current counts, and all partition-function normalizers.

The additional localization (R7) narrows the averaging problem to odd multiport root records. A useful next target is an averaged comparison of their source weights with the positive singleton-record and other positive contributions under the same \(\rho_u\). It must control the weighted terms in (R4); it cannot replace them by ordinary conditional spin moments.

No infinite-volume current limit, current-cluster finiteness theorem, critical power estimate, macroscopic derivative, or conformal conclusion is used or established in this review. The finite obstruction remains compatible with a nonnegative full matching-reflection average after compensation.
