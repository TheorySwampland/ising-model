# Actual IIC interior conditioning and finite component histories

EH-v1; Ising 3.3.3; 2026-10-09 UTC. Author: foundation_audit. Frozen author candidate for complete nonauthor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Actual law and result

Let \((n_1^\infty,n_2^\infty)\) have the original pair-plus-vacuum IIC law \(\mathsf I=P^{0\infty,\varnothing}\). Write \(C_0\) for its complete positive-union component of the retained origin and \(H_0=\mathbb Z^3\setminus C_0\), with induced retained edges. All currents are recorded on the common lattice edge set, with omitted counts zero. Set
\[
n_j^{\rm in}(e)=n_j^\infty(e)\mathbf1_{\{e^-,e^+\in C_0\}},
\qquad
n_j^{(0)}(e)=n_j^\infty(e)\mathbf1_{\{e^-,e^+\notin C_0\}},
\qquad
Y_0=(C_0,n_1^{\rm in},n_2^{\rm in}).
\tag{EH1}
\]
Both crossing counts are zero since \(C_0\) is a complete component. The initial information \(\sigma(Y_0)\) includes the entire infinite root component's vertex set and its two internal integer-count arrays. It is larger than the sigma-field of its vertex set alone.

Use CK's canonical Borel kernel \(Q_H^\varnothing\) for the critical free vacuum current on any deterministic retained graph \(H\), and abbreviate \(K_H=(Q_H^\varnothing)^{\otimes2}\). The first conclusion is the actual conditional-law identity
\[
\mathcal L_{\mathsf I}(n_1^{(0)},n_2^{(0)}\mid Y_0)=K_{H_0}
\quad\text{almost surely}.
\tag{EH2}
\]
This extends the conditioning information in CK17. It concerns currents already sampled in the original IIC, not a newly sampled spin field.

The second conclusion concerns a specified exploration of those same two exterior currents. Query vertices may be chosen as arbitrary measurable functions of \(Y_0\), an independent random tape, and earlier complete queried component records. Each query at a present vertex reveals its whole positive-union component with both internal count arrays and its zero crossing counts; an absent vertex or an idle instruction reveals nothing. After every finite number of such queries, and at every almost surely finite stopping time in this discrete history, the actual unexposed currents are conditionally \(K_H\) on the remaining induced graph. Complete finiteness of all queried components is supplied by the now independently reviewed DV theorem.

The exact conditional statements are proved below. No general assertion is made after arbitrary extra observation of unrevealed exterior counts. There is no current FKG, current-support order, spin conditioning, macroscopic comparison or positive-amplitude claim.

## 2. Finite original components retain the internal record

Start with CK10's unchanged Gaussian physical source experiment at real width \(s\):
\[
\pi_s(a,b)=\frac{w_s(a)w_s(b)G(a-b)}{V_s},
\qquad (n_1,n_2)\mid(a,b)\sim P^{ab,\varnothing}.
\tag{EH3}
\]
Translate everything by \(-a\). Denote the translated complete component by \(C_s\), the two translated currents by \(\widetilde n_{j,s}\), and their internal and external erasures by the analogues of EH1. Put \(Y_s=(C_s,n_{1,s}^{\rm in},n_{2,s}^{\rm in})\).

For fixed \(a,b\), every possible finite component vertex set \(C\) containing the physical marks and every full two-color internal record \(r\) give a finite-edge event: the prescribed internal counts connect \(C\) to \(a\), and all incident crossing counts are zero. In finite volume its current weight factors into the internal weight, zero crossing weights, and two independent vacuum sums on the true induced complement. Both sources are internal; when \(a=b\) the physical root is retained even though the parity source cancels.

Passing this identity to the fixed-source infinite law uses FE local-count TV and CK's vacuum kernel convergence in the complement. It may be passed in undivided form, so a record of zero limiting probability causes no division. For positive-probability records one obtains the conditional product kernel. This is the same finite-complete-record mechanism proved in ID §3 and used for component vertex sets in CK §5, now keeping the internal counts explicitly.

After translation the kernel depends only on \(C_s\), not on the internal record or on the original pair. Summing the countable physical source mixture and its countable finite component records therefore proves
\[
\mathcal L(n_{1,s}^{\rm out},n_{2,s}^{\rm out}\mid Y_s)
=K_{\mathbb Z^3\setminus C_s}.
\tag{EH4}
\]
The prior \(\pi_s\), the full source coefficients and \(V_s\) have not been changed. This is neither the proper-Q source law nor a four-independent-current law.

## 3. Passing the enlarged information to the IIC

CK §6 proves joint local convergence of the complete component mask and the original translated local integer counts. Its proof replaces a finite list of complete membership bits by internal-connection bits in a large return box, pays AR's \(C/L\) error, passes the original local IIC limit at fixed box, and then removes that box. It applies to bounded tests of all the specified counts jointly, not only to exterior-erased counts.

On each finite edge set, both erasures in EH1 depend on only the count and the two endpoint membership bits. Applying these finite-coordinate maps gives
\[
(C_s,n_{1,s}^{\rm in},n_{2,s}^{\rm in},
     n_{1,s}^{\rm out},n_{2,s}^{\rm out})
\Longrightarrow_{\rm local}
(C_0,n_1^{\rm in},n_2^{\rm in},n_1^{(0)},n_2^{(0)}).
\tag{EH5}
\]
The right-hand variables are the indicated functions of the already sampled IIC currents. Infinite root-component finiteness is neither assumed nor needed.

For a bounded cylinder function \(a\) of \(Y_s\) and a bounded finite-edge two-current function \(b\), EH4 gives
\[
E[a(Y_s)b(n_{1,s}^{\rm out},n_{2,s}^{\rm out})]
=E[a(Y_s)K_{\mathbb Z^3\setminus C_s}(b)].
\tag{EH6}
\]
The left side converges by EH5. For the right side, CK6 and the tensor-product TV inequality approximate \(K_{\mathbb Z^3\setminus C}(b)\), uniformly in every mask \(C\), by the finite-free-box kernel expectation on that complement. At a fixed approximating box this is a function of finitely many mask bits, so EH5 applies to its product with \(a\). Removing the approximating box uniformly proves that the right side tends to \(E_{\mathsf I}[a(Y_0)K_{H_0}(b)]\).

Equality for these test functions identifies EH2. More explicitly, for each count-cylinder event, a monotone class extends the equality from \(a\)'s generating cylinders to all bounded \(\sigma(Y_0)\)-measurable tests. The internal and external count products and the mask space are standard Borel, with countable generating cylinder algebras. One common null set therefore identifies the conditional external measure on all of its cylinder events and hence on its whole product sigma-field.

This is the step that would be missing if one simply conditioned CK17 on more information. The proof uses the finite-record identity EH4 and the joint actual-law convergence; a tower argument from CK17 alone has not been substituted for it.

## 4. Finite complete-record factorization on every retained graph

We next prove a deterministic-graph lemma. Fix any retained vertex/edge graph \(H\), and sample \((n_1,n_2)\sim K_H\). By DV all its positive-union components are finite almost surely. For a present query vertex \(z\), let \(\mathcal R_z\) be its complete record. A record \(r\) consists of a finite retained vertex set \(S(r)\) containing \(z\), the two integer-count arrays on its internal lattice edges, and zero counts on every retained crossing edge. It includes isolated roots. Impossible records have probability zero.

The set of records is countable. Each event \(\{\mathcal R_z=r\}\) is determined by the finitely many lattice edges incident to \(S(r)\), together with the finite mask information there. The specified positive union must connect all of \(S(r)\). Write \(p_H^z(r)=K_H(\mathcal R_z=r)\) and erase all edges incident to \(S(r)\) from the sampled counts to obtain \(n^{\rm rem}\). Then, for every bounded measurable two-current function \(b\),
\[
E_{K_H}\!\left[\mathbf1_{\{\mathcal R_z=r\}}b(n^{\rm rem})\right]
=p_H^z(r)\,K_{H\setminus S(r)}(b).
\tag{EH7}
\]

To prove EH7 first take \(b\) to depend on finitely many edges and exhaust \(H\) by finite free boxes containing the record and those edges. Finite current weights factor exactly as in §2, now with two empty sources in the component and in the complement. Thus the finite identity is \(p_{H_N}^z(r)K_{H_N\setminus S(r)}(b)\). Local-count TV from CK passes its left side and the record probability; CK6 for the fixed graph \(H\setminus S(r)\) passes its remaining kernel. Their limits give EH7 without dividing by \(p_H^z(r)\). A monotone class extends \(b\) to the full exterior product sigma-field. On positive atoms division gives the usual conditional law; zero atoms impose no condition.

All functions used here can be chosen measurably in \(H\). In fact the validity test for a finite record is a finite mask/count condition; CK gives Borel probabilities of every such finite-edge event. The complement operation \(H\mapsto H\setminus S(r)\) is Borel, and CK already constructs its full current probability kernel. Therefore the right side of EH7 is Borel in \(H\) for every bounded measurable \(b\). These statements hold for each deterministic \(H\), rather than on unrelated graph-dependent probability-one sets that would have to be intersected over an uncountable collection.

For an absent root or an idle query use a blank record with \(S(r)=\varnothing\), leave the currents unchanged and set its probability to one. EH7 then has the same identity interpretation. DV and countability imply that finite or blank records exhaust the record law for every \(H\).

## 5. Predictable histories of the actual IIC exterior

Let \(U\) be an auxiliary random tape independent of the entire IIC experiment. All probability statements involving it are on this independent extension of \(\mathsf I\). Reveal it as initial information; this is convenient and does not leak any current information. Put \(\mathscr F_0=\sigma(Y_0,U)\). EH2 still gives \(K_{H_0}\) conditionally on \(\mathscr F_0\).

Recursively, let \(z_k\in\mathbb Z^3\cup\{*\}\) be \(\mathscr F_{k-1}\)-measurable, where \(*\) means idle. At a present vertex reveal its complete component record \(\mathcal R_k\) in the currently unexposed **original** pair; otherwise return the blank record. Put
\[
S_k=S(\mathcal R_k),\qquad
H_k=H_{k-1}\setminus S_k,\qquad
\mathscr F_k=\sigma(\mathscr F_{k-1},z_k,\mathcal R_k).
\tag{EH8}
\]
The original remaining counts \(n_j^{(k)}\) are obtained from \(n_j^\infty\) by retaining only edges of \(H_k\); no fresh currents are drawn in this description.

For every \(k\ge0\),
\[
\mathcal L_{\mathsf I}(n_1^{(k)},n_2^{(k)}\mid\mathscr F_k)
=K_{H_k}\quad\text{almost surely}.
\tag{EH9}
\]
Proof is by induction. Conditional on \(\mathscr F_{k-1}\), the graph and selected root are fixed and the remaining current law is \(K_{H_{k-1}}\). Apply the Borel identity EH7, sum the countable possible query/record values, and test against an arbitrary bounded \(\mathscr F_{k-1}\)-measurable variable. This is exactly the defining conditional-expectation identity for EH9. The random graph may take uncountably many values, but Borel kernel integration of the pointwise deterministic-graph identity is legitimate. No atom in the graph distribution is required.

Each record is finite conditionally on the past by DV applied to its realized graph; integration preserves probability one. There are countably many steps, so on one event all queried components at finite steps are finite. An already removed vertex gives the blank identity step. Complete internal count information is retained in the filtration throughout, rather than forgotten between steps.

If \(\tau\) is any almost surely finite stopping time for this discrete filtration, the same conclusion holds:
\[
\mathcal L(n_1^{(\tau)},n_2^{(\tau)}\mid\mathscr F_\tau)
=K_{H_\tau}.
\tag{EH10}
\]
For a bounded test, split an \(\mathscr F_\tau\)-event into its intersections with \(\{\tau=k\}\), use EH9 on each, and sum. Boundedness and total probability one justify the countable sum. There is no conclusion at an infinite stopping index and no estimate on the number, size or location of the explored components.

EH7–9 also prove equality of the full finite exploration history with a recursive procedure that, at each step, draws a fresh pair from the current \(K_H\) and keeps its queried record. This is equality of the actual record/query law, including internal counts and independent tape; the original experiment still has its pre-sampled remaining currents. It is not inferred from a one-time marginal.

## 6. A fixed summable-clock consequence and its limits

For completeness the usual ID clock construction now has the same actual-law meaning in this infinite initial complement. Fix a deterministic \(g\ge0\) with \(G_1=\sum_zg_z<\infty\) and a fixed \(T<\infty\). Include an independent rate-\(G_1\) Poisson proposal process with iid labels of law \(g_z/G_1\) in \(U\). When \(G_1=0\) there are no proposals. The number of proposals by \(T\) is finite almost surely, so EH9–10 apply. The total number of newly removed vertices is finite almost surely, although their original hole \(C_0\) is infinite.

The filtration may retain every proposal, or retain only effective removal times and their complete records together with \(Y_0\). In the latter case \(H_T\) is measurable from this coarser history \(\mathscr G_T\). Conditional expectation of the stronger-history identity, using that \(K_{H_T}(b)\) is already \(\mathscr G_T\)-measurable, gives
\[
\mathcal L(n_1^{\rm rem}(T),n_2^{\rm rem}(T)\mid\mathscr G_T)
=K_{H_T}.
\tag{EH11}
\]
This proves the actual conditional law even after the information supplied by waiting and by completed jumps. It uses the independently sampled full proposal tape as an intermediate filtration. It is not a claim that arbitrary current-dependent clock intensities leave the law unchanged. This is a direct extension of ID's finite-history mechanism once EH2, EH7 and DV are available, not a new general Markov-process construction.

The manuscript does not prove finite-source-to-IIC total variation for these histories. A policy may depend on the whole initial infinite component or all its counts and need not be continuous under local approximations. Nor does fixed-H full-record TV justify passing a varying source scale through such a policy. No new uniform rate, source normalization, occupation bound or macroscopic limit order is asserted.

## 7. Inputs, attribution and excluded inferences

The exact old inputs are CK1–17, FE/ID finite component factorization and the now completely reviewed DV finiteness/record theorem. CK's canonical free kernels, their Borel nature and their finite-edge continuity retain CK's authorship. DV is this author's preceding theorem and contributes no independent review vote in the present manuscript. The finite record and summable-clock mechanisms retain their FE/ID attribution.

The new steps are the actual IIC disintegration with its entire internal-count sigma-field, the measurable finite-record identity on arbitrary retained graphs, and the resulting explicit predictable finite-history conditional law in the original IIC complement. Root assigned this continuation and received a formula-level progress notice but supplied no proof construction or repair. These are bounded source attributions, not a claim of exhaustive literature priority.

The order of the first limit proof is the unchanged original finite-source law, then source width to the original IIC on fixed local coordinates, uniform finite-box approximation of the exterior kernel, and monotone-class identification. The deterministic-graph record lemma uses free exhaustion at fixed graph and fixed finite record. The history argument then uses exact conditional kernels, not a new limiting experiment. Arbitrary holes are kept free and all original retained couplings stay at \(\beta_c\).

The initial sigma-field in EH2 may be coarsened while preserving the displayed kernel identity if \(H_0\) remains measurable; otherwise the conditional law is the corresponding conditional mixture of \(K_{H_0}\). It cannot be arbitrarily enlarged by unrevealed exterior information without a new conditional analysis. No already sampled spin replica is identified with a fresh \(\mu_H\); no proper-Q or four-current experiment is substituted; no macroscopic \(\Omega,E,\Gamma\) cost or native positive response is paid. The fixed-power non-Gaussian conformal scaling limit remains open.
