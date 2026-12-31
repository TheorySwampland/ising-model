# Independent review of the late folded three-port measures

Research date: 2026-10-06. Reviewer: the amplitude branch of the independent Ising 3.3.2 unit. This is a read-only review of the fixed checkpoint 24a0185f8b342206a27ef52c0f932224f965604f in TheorySwampland/ising-model. No later commit was followed. No current or spin checker, enumeration, sampler, or numerical experiment was run. Metadata hashing was used solely to identify the read text.

## Verdict

**Accepted under the stated finite-graph hypotheses.** The complete new author manuscript, Sections 1–9 and equations (1)–(24), and its complete accompanying review were read. The complete frozen predecessor and predecessor review were also read. The original 3.3.2 root audit's folded-domain section was reread for comparison. No material mathematical error was found.

The new manuscript restores the exact change of measure from an ordinary independent sourced-plus-vacuum component to the folded single-current record. Its factor \(\Xi_C\) is genuinely necessary. The area-exponential lower bound applies to the factor obtained from full homogeneous nearest-neighbor boxes by the exact matching-edge subdivision. It gives a new obstruction to a uniform pointwise bound on that factor in this full-box family.

The prior root obstruction remains valid with exactly its original scope: some admissible three-port records have a negative bracket, so a recordwise positivity proof fails. Neither the old obstruction nor the new area-exponential factor disproves the complete reflected spin inequality. The new result does not provide an averaged source mass, a Binder-scale estimate, or the signed macroscopic radial estimate required by the original problem.

## Fixed input

The repository tree was read only at the specified checkpoint and contained the four source paths below with the displayed blobs. The two new files were fetched by their supplied blob IDs. Local byte hashes and Git blob hashes reproduce the pinned values.

| Source in the 3.3.3 work directory | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| folded-three-port-current-measures.md | 26771 | b887a63cf43dd1becfe02c83a7d8136a2440692f | a2d07e0cb5702012ca43755b3d53234286cad5f4ade8b14b3bc8b9f969183c8d |
| review-folded-three-port-current-measures.md | 17282 | 3091917fbaa3216cb1a07e4ef3b628098401bfc6 | 7cb41f88f867b2ab4419b53c34455d3831c29c170048a462820e3a83e17e18d5 |
| dobrushin-folded-domain-source-weights.md | 17811 | f6e4b2de0ac3551aa94bf2c78d86015f0beff567 | 3f647eda9ca437db0c03e742ace8d13d83e504a0a92af21546b268a9bd6d4239 |
| review-dobrushin-folded-domain-source-weights.md | 18580 | a5997a27b07099450f8bd9166bf529e9a05a770b | 42a524922155d0df0d8562b99b708f8fb8b152382ef931eea37161271a74c231 |

The exact repository prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/. The separate input manifest preserves complete URLs, local copies, the checkpoint tree association, and reading depths.

The new peer review discloses that its root participated in the component-normalizer and recoloring derivations. Its acceptance label was not treated as an additional independent certification. The calculations below independently reconstruct the source factors, switches, and full-box interpolation.

## Current law and exact source factor

All graphs here are finite and free, at zero field, with nonnegative finite pair couplings and the stated reflection symmetry. The strict halves have no direct connecting edge; the fixed separator remains in the central domain. The current partition
\[
Z_A(F)=\sum_{\partial n=A}\prod_e J_e^{n_e}/n_e!
\]
uses normalized spin counting measure. Thus an isolated vertex contributes one to \(Z_0\). Comparing different vertex sets introduces no hidden factor \(2^{|V|}\).

Fix a connected positive-half record \(C\) containing \(u\), and put \(E_C=G\setminus C\), \(\theta E_C=G\setminus\theta C\), and \(D_C=G\setminus(C\cup\theta C)\). For even \(A\subset C\), the folded single-current record has mass
\[
\mu_A^G(\mathcal N,\widehat C=C)
=\frac{\mathcal B_C(A)Z_0(D_C)}{Z_A(G)}.
\tag{LF1}
\]
Every crossing count of both \(C\) and \(\theta C\) vanishes, because a zero folded count has two nonnegative summands. The two reflected inside restrictions have source sets \(A,0\) and a connected union. There is one vacuum restriction on \(D_C\).

For the ordinary component under \(\mathbf Q_A^G=\mu_A^G\otimes\mu_0^G\), the same record instead has mass
\[
\mathbf Q_A^G(\mathcal C=C)
=\frac{\mathcal B_C(A)Z_0(E_C)^2}{Z_A(G)Z_0(G)}.
\tag{LF2}
\]
There are two independent exterior vacuum restrictions, both on \(E_C\). Dividing LF1 by LF2 gives precisely
\[
\Xi_C=\frac{Z_0(G)Z_0(D_C)}
{Z_0(E_C)Z_0(\theta E_C)}
=\frac{Z_0(G)Z_0(D_C)}{Z_0(E_C)^2}.
\tag{LF3}
\]
The source correlation \(g_A^G\) does not disappear from a weighted observable merely because it cancels in this ratio of record probabilities.

The restriction \(A\subset C\) is essential. For the four-source set \(uabc\) and a record capturing just one port \(p\), the folded exterior factor is \(Z_{qr}(D_C)\), while the ordinary one is \(Z_{qr}(E_C)Z_0(E_C)\). Their ratio is \(\Xi_C g_{qr}^{D_C}/g_{qr}^{E_C}\) when the latter denominator is positive. If it vanishes, both four-source record masses vanish. The corresponding positive pair-source record need not vanish, so division by that exterior source correlation cannot be imposed on the singleton budget. The new manuscript handles this case in the unnormalized sums.

A positive connected record supports every even inside source set: use paths pairing the sources and add count two on a spanning tree. This validates the connected-record ratios and the assertion that a positive pair-source all-three-port record also supports a positive four-source record. Zero couplings during the later interpolation are used only for partition ratios; no impossible normalized source law is introduced there.

## Complete three-port decomposition

The folded source exchange in the predecessor is self-contained. At a fixed folded total, select a supported path from \(u\) to its first separator hit and interchange its paired half-edge colors. The path operation preserves factorial weight after strand labeling, changes only the source parity at \(u,u'\), and leaves doubled plane-edge counts fixed. The opposite-root source sector must hit the separator because its other sources are all in the opposite strict half. This proves the same-side-minus-opposite-side identities used in new equation (7), with the complete source normalizers.

For three distinct ports, record classification gives all four terms in
\[
\mathcal W=L_1+L_2+M-T.
\tag{LF4}
\]
On a singleton record, the spectator difference is \(G_{qr}^G-g_{qr}^{D_C}\ge0\). On a two-port record, the four-source inside boundary is odd and its weight vanishes, leaving the full positive pair contribution \(L_2\). On an all-three-port record, the three pair-source terms form \(M\), while the full-source term forms \(T\). The latter has exactly the normalization
\[
T=g_{uabc}^G\,
\mu_{uabc}^G(\mathcal N,\ P\subset\widehat C)
\le g_{uabc}^G-g_{u'abc}^G.
\tag{LF5}
\]
It is a source-weighted mass. A small vacuum probability of a large record is not an estimate for LF5.

For a fixed recorded \(C\), the spectator kernel uses independent currents with laws \(\mu_{qr}^G\) and \(\mu_0^{D_C}\). Switching a supported \(qr\)-subcurrent only inside \(D_C\) gives
\[
Z_{qr}(G)Z_0(D_C)\,\mathsf r_{qr}(C)
=Z_0(G)Z_{qr}(D_C).
\tag{LF6}
\]
Thus \(\mathsf r_{qr}(C)=g_{qr}^{D_C}/G_{qr}^G\). The event is false when a spectator endpoint is missing from \(D_C\). A zero central source partition also gives a zero event probability directly from LF6. This reproduces the singleton routing failure and the unit failure probability on two-port and three-port records, proving new equations (11)–(13).

The kernel is sampled after \(C\) is fixed. It does not supply one independent spectator realization valid for every possible deleted domain, and it gives no comparison of the two sides of equation (13).

For \(T>0\), the law \(\pi_3\) in equation (14) is the folded four-source record conditioned on no plane hit and on all three ports being captured. It is not the predecessor's vacuum record law. Dividing the pair and four-source inside weights gives
\[
r_p(C)=\frac{\mathcal B_C(up)}{\mathcal B_C(uabc)}.
\]
On the event that the two inside currents connect all of \(C\), a \(qr\)-path is supported, so the internal switch preserves this event and gives
\[
\mathcal B_C(uabc,0)=\mathcal B_C(up,qr).
\]
Expanding the two source sectors proves the factor \(1/g_{qr}^{G[C]}\) and the quotient of complete-connectivity probabilities in new equation (16). Its numerator and denominator refer to different source laws. A switch against an added full-domain spectator could change \(C\), \(D_C\), and \(\Xi_C\), so it would not preserve the old record argument without another proof.

## The old record obstruction is unchanged

The predecessor's vacuum-record bracket for an all-three-port record is
\[
B_P(C)=
\sum_p h_p\frac{\mathcal B_C(up)}{\mathcal B_C(0)}
-\frac{\mathcal B_C(uabc)}{\mathcal B_C(0)}.
\]
Multiplying by its true vacuum-record mass and by \(1-G_{uu'}\) gives the contribution
\[
\frac{Z_0(D_C)}{Z_0(G)}
\left[\sum_p h_p\mathcal B_C(up)-\mathcal B_C(uabc)\right].
\tag{LF7}
\]
The new all-three-port expression
\[
T\pi_3(C)\left[\sum_p h_pr_p(C)-1\right]
\]
is exactly LF7. The restored \(\Xi_C\) therefore changes the representation, not the sign of any such contribution.

On an induced three-arm tree of arm length \(m\), let \(s=\sinh J\), \(c=\cosh J\), \(t=\tanh J\). Exact complete-count sums give
\[
\mathcal B_C(0)=(s^2)^{3m},\qquad
\mathcal B_C(uabc)=(sc)^{3m},\qquad
\mathcal B_C(up)=(sc)^m(s^2)^{2m}.
\]
Both even currents being zero is excluded on each required even tree edge, giving \(c^2-1=s^2\); no positive even count is dropped. Hence \(r_p=t^{2m}\). In the normalized form (16), the two connectivity probabilities are respectively \(t^{4m}\) and one, while \(g_{qr}^{G[C]}=t^{2m}\), reproducing the same ratio.

Since the actual full-graph spectators satisfy \(0\le h_p\le1\), the new all-three-port bracket is at most \(3t^{2m}-1<0\) when \(t^{2m}<1/3\). The old bracket has the same sign. The induced orthogonal three-arm tree can be realized as a positive-probability exact record inside a full symmetric cubic box at any fixed \(J>0\), including \(\beta_c\), by fixing its crossing counts to zero. This admissibility was already proved in the predecessor and retained correctly by the root audit.

The new manuscript does not turn that finite-record obstruction into a negative complete expectation, and does not give a lower bound on the record's probability uniform in arm length or volume. No amendment of the old root obstruction's mathematical scope is necessary.

## Spin and parity interpretations of the factor

Integrating the spins in \(C\) and \(\theta C\) with normalized counting measure gives their central-boundary functions \(\Phi_C,\Phi_{\theta C}\). There are no edges directly between the two sets. Consequently the full partition has both factors, whereas each one-sided partition has one. This proves
\[
\Xi_C=
\frac{\langle\Phi_C\Phi_{\theta C}\rangle_{D_C}}
{\langle\Phi_C\rangle_{D_C}\langle\Phi_{\theta C}\rangle_{D_C}}.
\tag{LF8}
\]
Expanding each edge factor as \(\cosh J(1+\tanh J\,\sigma_x\sigma_y)\), and then summing over \(C\), leaves a polynomial in the central spins with nonnegative coefficients and even monomials. GKS applies coefficientwise to the two polynomials and gives \(\Xi_C\ge1\). Coordinatewise monotonicity of those even polynomials is not assumed.

The reciprocal identity also passes an independent normalization check. Fix the total labeled multigraph of a vacuum current on \(G\) and an independent vacuum current on \(D_C\). Outside \(D_C\), every strand is in the large-graph color. The set \(T_C\) of central vertices receiving odd flux from \(C\) depends only on that fixed total outside the central domain and has even cardinality.

On the event that each central total-support component contains an even number of \(T_C\) vertices, choose a supported \(T_C\)-subgraph from the total alone. Move all strands incident to \(C\) into the second color, then switch the chosen central subgraph. The first output is a vacuum current on \(E_C\), the second a vacuum current on \(\theta E_C\). At central vertices the two parity toggles cancel. At vertices of \(C\) the transferred full incident degree is even. The restriction of any output second current to \(D_C\) witnesses the same compatibility event, so the selected subgraph reverses the map.

At a fixed labeled total all colorings have the same factorial prefactor; exclusive-domain edges have a forced color on each side of the bijection. Therefore the unnormalized compatible input mass is \(Z_0(E_C)Z_0(\theta E_C)\). Division proves
\[
(\mu_0^G\otimes\mu_0^{D_C})(\mathscr E_C)=\Xi_C^{-1}.
\tag{LF9}
\]
Isolated central vertices are included in the parity test. Plane edges are ordinary shared-domain edges in this independent-current experiment; the doubled-count restriction from the separate folded single current is not copied into it.

A failed compatibility event forces a central component to receive odd flux from each side, hence a positive-support connection between the sides. The reverse implication fails when connecting crossing counts are positive and even. Thus LF9 is a parity-compatibility probability, not a no-crossing probability. Its denominator remains present in \(\Xi_C-1\).

## Area-exponential bound in full homogeneous boxes

The homogeneous graph in this assertion is the original unsubdivided box \(\Lambda_L\). The folded component and \(\Xi_C\) are defined after subdividing its matching cross edges. Subdivision preserves the original-spin marginal after summing the auxiliary spins; it does not identify the entire integer-current law with that on the original graph.

For an original cross coupling \(J\), put \(\tanh^2L=\tanh J\). Summing the central spin in the full graph yields the multiplicative factor \(e^J\). In the two one-sided graphs, its pendant spin contributes a combined factor
\[
\cosh^2L=e^J\cosh J.
\]
The central graph consists of isolated midpoint spins and has partition one. Hence, for \(C=\Lambda_+\),
\[
\Xi_C=
\frac{Z_0(\Lambda)}
{Z_0(\Lambda_+)Z_0(\Lambda_-)\prod_{e\in\mathcal I}\cosh J_e}.
\tag{LF10}
\]
This confirms every subdivision constant. Equivalently, in the original unsubdivided vacuum current,
\[
\Xi_C^{-1}
=\mu_0^\Lambda(n_e\text{ even on every matching cross edge}).
\]
All cross-edge counts are summed, including positive even ones.

For the stated full box
\[
\Lambda_L=\{1-L,\ldots,L\}\times\{-L,\ldots,L\}^2,
\]
pair \(L\) disjoint neighboring interface vertices in each of the \(2L+1\) rows. This supplies exactly \(L(2L+1)\) disjoint interface plaquettes. Retain their two internal-half edges, keep every matching coupling at \(J\), and set other internal-half couplings to zero. The remaining components are these plaquettes, unmatched matching bridges, and isolated vertices.

Each plaquette has partition \(\cosh^4J+\sinh^4J\), and its denominator in LF10 is \(\cosh^4J\). It contributes \(1+\tanh^4J\); every bridge and isolated vertex contributes one. This establishes the stated exact intermediate ratio. Its meaning at this stage is a positive partition ratio, even though the positive half is disconnected.

Restore each missing internal-half coupling together with its reflected partner. Differentiating LF10 in the common parameter gives
\[
\frac{d}{dJ_e}\log\Xi_C
=2\left(G_e^\Lambda-G_e^{\Lambda_+}\right)\ge0.
\tag{LF11}
\]
The factor two comes from the two reflected edges. The cross-edge cosine factors are fixed. The sign is ordinary finite GKS domain monotonicity and persists by continuity from zero couplings. At the final coupling assignment all edges of the original box have the same positive \(J\), so
\[
\boxed{\Xi_{C_L}\ge
(1+\tanh^4J)^{L(2L+1)}.}
\tag{LF12}
\]

The final positive half is connected. A count-two spanning tree in it, with all other counts zero, gives a positive folded vacuum record. Adding source-pair paths yields a positive four-source record with all marked vertices inside that half. The construction therefore applies to the relevant source sectors. It is not merely an estimate for a thin graph embedded in the lattice: the sparse graph is used only as an interpolation starting point, and LF12 holds after every original homogeneous-box edge has been restored.

Taking \(J=\beta_c\) uses only its finiteness and positivity. No numerical coupling, critical exponent, one-arm estimate, or infinite-volume current limit is required. The record \(C_L\) grows with \(L\); the theorem does not assert that a fixed finite record has an unbounded factor as an outer volume grows.

## Averaging and macroscopic scope

For an even source set contained in a record, LF1–LF3 imply
\[
E_{\mathbf Q_A^G}
\left[\Xi_{\mathcal C}
\mathbf1_{\{\mathcal C\subset V_+,\ A\subset\mathcal C\}}\right]
=\mu_A^G(\mathcal N,\ A\subset\widehat C)\le1.
\tag{LF13}
\]
This is only a finite normalized mass bound. It is not uniform integrability for a family of growing volumes. In particular, for the full-half record in LF12,
\[
\mathbf Q_A^{G_L}(\mathcal C=C_L)
\le\Xi_{C_L}^{-1}
\le(1+\tanh^4J)^{-L(2L+1)}
\]
whenever \(A\subset C_L\). A large factor necessarily comes with a correspondingly small unweighted record probability; no lower bound on their product follows. Here \(G_L\) denotes the subdivided graph used in the folded identities.

Thus the new theorem rules out replacing \(\Xi_C\) by a universal pointwise constant over records and boxes. It does not rule out compensation after source-weighted averaging, does not refute uniform integrability, and does not establish it either. Even almost sure finiteness of a limiting ordinary source component would not alone dominate the volume-dependent weights on large records.

Equation (13) remains the required finite comparison. A proved uniform finite-box spin inequality could subsequently pass through fixed-mark free-state spin moments. Passing the weighted current representation itself would require an additional weighted-tail argument. The manuscript proves neither passage for the unresolved comparison.

There is consequently no new scale estimate for the Gaussian Binder mass, no comparison at the original macroscopic radial scale, and no control of the signed primitive \(\int(k_N-\kappa)\,dN/N\) or of \(\nu_{N,z}(q_N-k_N)\). The accepted results add a precise source-weighted target and a full-box obstruction to discarding its change-of-measure factor. They do not alter the already reviewed GM, TA, BD, or VC conclusions.

## Primary-source reading boundary

The new and predecessor manuscripts disclose their primary reading of Aizenman's arXiv:2509.02850v3 appendices, Aizenman–Duminil-Copin arXiv:1912.07973v4, Duminil-Copin–Lis–Qian's 2021XORII switching principle, and the finite GKS statements in arXiv:2510.23423v2. Those disclosures were read as provenance, not counted as fresh reading by this reviewer.

The current normalizations and general switching statement in Aizenman–Duminil-Copin Sections 3.1–3.2 had already been directly checked by this branch earlier in the present batch. This late review did not freshly open the full Aizenman appendices or the entire other primary papers. The finite folded path exchange, localized spectator switch, central recoloring, spin expansion, and paired-edge derivative actually used here were reconstructed explicitly above. No external thermodynamic or conformal theorem is imported on the strength of a review label.

The fixed-checkpoint source review is complete. No later repository state, new checker execution, or canonical-file edit belongs to this review.
