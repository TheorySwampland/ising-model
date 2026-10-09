# Proper-Q higher root moments: a bounded source check and a failed comparison

Ising 3.3.4; HM checkpoint; author `/root/audit_native`; 2026-10-09 UTC. This is an exact research checkpoint, not a proof of a new scale-uniform higher moment. Existing manuscripts, their reviews and every repository file remain unchanged. A separate nonauthor review is required before adopting the new finite comparison analysis as reviewed mathematics.

## 1. Outcome and actual scope

Fresh complete reading of peer 3.3.3 RM-v2 and its complete review confirms the proper-four-source bound

\[
 E_{Q_R}M_w^2\le 60\lambda_R^2/c_R. \tag{HM1}
\]

Those sources explicitly assert uniform integrability of \(M_w/\lambda_R\), not of its square, and do not assert a higher-query chain inequality. Fresh complete reading of FRA and its review identifies genuine all-order moments, but for an FK mass-biased probability at the scale \(\sqrt V\). That law is not the proper Q current probability below. Neither the law nor its normalization can be silently substituted.

A bounded primary check strengthens this distinction. ADC, arXiv:1912.07973v4, Appendix A.1–A.2, expressly notes that its two-visit argument does not extend to more than two visits; the corresponding general chain bound is proposed rather than established there. This observation concerns that proof and that statement. It is neither an impossibility theorem nor proof that the weaker annealed moment sought here is false. The later EGPS arXiv:2510.23423v1, §6, still uses the two-visit ADC inequality for the double current; its FK tree inequality has a different probability law. No whole-literature or whole-repository absence claim is made.

The precise obstruction below is to replacing a one-observer source comparison by a two-observer comparison. A five-vertex, positive-coupling integer-current example disproves that proposed comparison even when both single-source laws retain their appropriate source-containing root sets. It does **not** disprove

\[
 E_{Q_R}M_w^p\le C_p\lambda_R^p,\qquad p>2, \tag{HM2}
\]

in the original critical cubic model. HM2 remains unproved in the sources and derivations actually read here. No new estimate eliminating the Cauchy–Schwarz loss in CDT/LR is claimed.

## 2. The original law and an exact third-moment interface

First take a finite connected loopless graph with finite positive ferromagnetic couplings, zero field and free boundary conditions. Let \(w\ge0\), \(w\ne0\), and set

\[
 X=\sum_vw_v\sigma_v,\quad V=EX^2,\quad
 F_z=E(X\sigma_z),\quad F_*=\max_z F_z,\quad
 c=EX^4/V^2\in[1,3]. \tag{HM3}
\]

All source sets are symmetric differences. Physical ordered marks, including repetitions, remain present. The proper law is

\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y g(a\triangle b\triangle x\triangle y)}{cV^2},
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim\mathbb P^{abxy,0}. \tag{HM4}
\]

Here \(\mathbb P^{A,B}\) is the product law of two independent integer currents with sources A and B, on the same graph. Write \(K_a\) for the complete positive-support component of a in their union and
\(M_a=\sum_{z\in K_a}w_z\). Singleton roots and canceled physical source marks are retained. As in RM, \(M_w=M_a+M_b\), with overlap counted twice.

For fixed marks and an additional physical position z, let
\(A_0=a\triangle b\triangle x\triangle y\) and
\(B_z=b\triangle z\triangle x\triangle y\). Ordinary total-current switching, with any nonnegative function H of the total current, gives

\[
 g(A_0)E^{A_0,0}[\mathbf1_{\{a\leftrightarrow z\}}H]
 =G_{az}g(B_z)E^{az,B_z}[H]. \tag{HM5}
\]

The switched first current connects a and z; if \(a=z\), this is the trivial connection. Thus its indicator is one after switching. For \(H=M_a^2\), the same total-current root component is used on both sides, still rooted at **a**. Multiply HM5 by \(w_aw_bw_xw_yw_z\) and sum. Since \(M_a^3=\sum_z w_z\mathbf1_{\{z\in K_a\}}M_a^2\), one obtains the exact identity

\[
 \boxed{\quad
 cV^2 E_Q M_a^3
 =\sum_{a,b,x,y,z}w_aw_bw_xw_yw_z
      G_{az}g(B_z) E^{az,B_z}[M_a^2].
 \quad} \tag{HM6}
\]

There is no bound or source deletion in HM6. The four original physical marks have exactly their original weights and the proper-Q factor \(cV^2\) is unchanged. Its right side is an integrated two-visit quantity under a **mixed-source pair** \((az,B_z)\), rather than under a source-plus-vacuum law. No history is resampled and no new nominal NS policy is introduced.

An optional normalization makes the change of law visible. Define the finite positive mass

\[
 Z_1=\sum_{a,b,x,y,z}w_aw_bw_xw_yw_zG_{az}g(B_z)
     =cV^2E_QM_a. \tag{HM7}
\]

Let \(\Pi\) sample the five physical positions with these weights divided by \(Z_1\), then currents with sources \((az,B_z)\). It follows exactly that

\[
 E_QM_a^3=E_QM_a\,E_{\Pi}M_a^2. \tag{HM8}
\]

This \(\Pi\) is a root-mass-biased, switched probability. It is **not** Q. To check the scale of its normalizer, sum a in HM7 and put \(S_3(z)=E(X^3\sigma_z)\). Then

\[
 Z_1=\sum_z w_zF_zS_3(z)
 \le 3V\sum_z w_zF_z^2
 \le 3V^2F_*,\qquad E_QM_a\le 3F_*/c. \tag{HM9}
\]

These are the existing four-spin Lebowitz contraction and positive-source inequalities used in RM. A new bound \(E_{\Pi}M_a^2\le C F_*^2\) would therefore be sufficient for \(E_QM_a^3\le3CF_*^3/c\); by symmetry and \((r+s)^3\le4(r^3+s^3)\), it would give \(E_QM_w^3\le24CF_*^3/c\). **The bound under \(\Pi\) has not been proved.** HM8 identifies exactly the changed law at the first unclosed step; it is not a payment of that step or an independent high-moment theorem.

## 3. What the existing source comparison actually controls

For feasible even sources A,B and deterministic source-containing physical root sets \(R_A\supset A\), \(R_B\supset B\), RM6 proves, for one observer u,

\[
 \mathbb P^{A,B}\{u\leftrightarrow R_A\cup R_B\}
 \le \mathbb P^{A,0}\{u\leftrightarrow R_A\}
    +\mathbb P^{0,B}\{u\leftrightarrow R_B\}. \tag{HM10}
\]

The proof factors the complete vacuum component of u and uses \(1-r_Ar_B\le(1-r_A)+(1-r_B)\), with both deleted-domain correlation ratios in [0,1]. Its output is a one-observer probability. It is not a stochastic domination statement for all increasing events. Multiplying two separately obtained bounds would require a joint-law comparison that HM10 does not provide.

For a deterministic root set R define

\[
 H_R(u,v)=\{u\leftrightarrow R\}\cap\{v\leftrightarrow R\}.
\]

The tempting replacement

\[
 \mathbb P^{A,B}H_{R_A\cup R_B}(u,v)
 \mathrel{\leq ?}\mathbb P^{A,0}H_{R_A}(u,v)
                    +\mathbb P^{0,B}H_{R_B}(u,v) \tag{HM11}
\]

is false. The next section disproves it with actual integer-current probabilities and also records precisely what happens if all terms are instead rooted at a single common point.

## 4. Exact positive-coupling counterexample to HM11

Use the graph with five distinct consecutive vertices \(a,u,z,v,b\) and exactly the four edges
\(au,uz,zv,vb\). It is a nearest-neighbor path subgraph of the cubic lattice, not a complete cubic box. Give every edge coupling \(J>0\), and set \(t=\tanh J\). Take

\[
 A=a\triangle z,\quad B=z\triangle b,\quad
 R_A=\{a,z\},\quad R_B=\{z,b\}. \tag{HM12}
\]

On a tree the source boundary determines the parity of every edge separately: its parity is the source parity on either side of the cut created by that edge. The factorial current weights then factor over edges. An even edge has conditional partition factor \(\cosh J\), an odd edge has factor \(\sinh J\). An odd edge is always occupied. For an edge even in both independent colors, the probability of no occupation is \((\cosh J)^{-2}\), so the union occupation probability is

\[
 1-(\cosh J)^{-2}=t^2. \tag{HM13}
\]

Distinct edges have independent occupations in this tree calculation. This includes all positive even decorations; it is not a parity-only approximation or a minimal-current restriction.

Under \(\mathbb P^{az,zb}\), the first color forces occupation of \(au,uz\); the second forces \(zv,vb\). Their union is the whole path, and hence the two observers u,v are in \(K_a=K_z\) with probability one. Under \(\mathbb P^{az,0}\), u is already connected to z, while v reaches \(R_A\) exactly when the doubly even edge zv is occupied. Under \(\mathbb P^{0,zb}\), v is already connected to z, while u reaches \(R_B\) exactly when the doubly even edge uz is occupied. Therefore

| Probability law | Forced occupied edges | Joint event | Exact probability |
|---|---|---|---|
| \(\mathbb P^{az,zb}\) | au, uz, zv, vb | \(H_{R_A\cup R_B}(u,v)\) | 1 |
| \(\mathbb P^{az,0}\) | au, uz | \(H_{R_A}(u,v)\) | \(t^2\) |
| \(\mathbb P^{0,zb}\) | zv, vb | \(H_{R_B}(u,v)\) | \(t^2\) |

Thus HM11 would read \(1\le2t^2\), false for every \(0<t<1/\sqrt2\). The same three probabilities are obtained if all three events are \(\{u,v\in K_z\}\): the common anchor is then the midpoint **z**.

For completeness, keeping instead the original anchor **a** in all three laws gives

\[
 \mathbb P^{az,zb}\{u,v\in K_a\}=1,\quad
 \mathbb P^{az,0}\{u,v\in K_a\}=t^2,\quad
 \mathbb P^{0,zb}\{u,v\in K_a\}=t^4. \tag{HM14}
\]

The last event requires both doubly even edges au and uz, whereas zv is forced. Consequently the common-a version also fails throughout \(0<t<1/\sqrt2\). No root relabeling is hidden in these computations.

This mixed pair is compatible with the algebra in HM6: choose the original formal x and y both equal to z. Then \(A_0=ab\) and \(B_z=bz\); with strictly positive weights on these vertices that physical tuple has positive proper-Q probability in this finite graph. The example therefore exposes a real mixed-source issue after switching, rather than an arbitrary scalar probability calibration.

Its limitations are just as specific. No occurrence frequency, typicality, NS reachability as a residual cubic graph, infinite-volume occurrence statement, or macroscopic Gaussian weight is inferred from this finite tuple. No inequality in HM2 is contradicted, even on this finite graph. The false statement is the universal two-observer source-domination principle HM11 (and the explicitly calculated common-root variants), not the original one-observer HM10.

## 5. Infinite-volume and full-Gaussian meaning of the exact interface

The finite calculations above do not require an NS stopping time. To pass the **equality** HM6, retain more than a one-sided path-witness bound. KS §2 gives almost-sure finiteness of all complete positive-support components at criticality for each fixed pair of finite even sources, including both allocations in HM5. Its proof uses the already established critical double-vacuum input, a bounded fixed-path parity tilt in each color, and a finite modification of support. The constants are not uniform in the source positions. The complete rooted-component argument in critical-rooted-exhaustion §4 consequently applies to each of these fixed allocations: a specified finite support component, including its closed edge boundary, is a cylinder atom; the limiting finite-component probabilities sum to one. Countable-atom convergence therefore gives total-variation convergence of that **finite rooted-support datum**, not of the full infinite current law. This passes bounded functions of the complete root component, including the two sides of HM5 with finitely many observers, in true free outer boxes. It prevents an invalid replacement of a global switched connection indicator by a local witness without accounting for its complement. Next increase the finite observer sets by nonnegative convergence.

At each fixed real R the full Gaussian source is summable, with \(W_R=\sum w_R<\infty\). Regardless of whether a complete current component is finite, \(M_a\le W_R\). All original four-mark sums and the added observer sums therefore have finite deterministic bounds at that R. In particular the expression before dividing HM6 is bounded by \(W_R^7\); finite-source and finite-observer cutoffs can be removed by nonnegative convergence, and bounded source sums give the same fixed-R identity. The source normalizer is always the actual \(c_RV_R^2\), not a pair-source normalizer. This passage claims no uniform-in-R convergence or high-moment estimate. Finiteness at each fixed R is distinct from HM2.

The elementary consequence \(E_QM_a^3\le W_R E_QM_a^2\) is available, but it brings an uncontrolled factor \(W_R/\lambda_R\) at the requested normalization. It does not close the missing mixed-source estimate in HM6. No exponent, regular variation, Gaussianizing sequence, or source odds bound is assumed to remove that factor.

Likewise, a future high moment would improve an event-to-occupation transfer only with its actual Q probability and original clock domination intact. It would not by itself remove inverse residual-source factors, target weights, likelihood flags, or a growing \(\lambda_R\) normalization from an information budget. No such downstream deduction is made in this checkpoint.

## 6. Reading, attribution and execution

The accompanying ledger identifies four complete freshly read moment objects: RM-v2, its full review, FRA and its full review. The critical equality passage additionally uses fresh complete reading of KS (146 LF) and critical-rooted-exhaustion (188 LF), plus the full KS section of the existing P22 review (LF 120–149); no fresh complete P22 review or ADS paper audit is claimed. RM's earlier cache pin is retained; the seven repository blobs were checked against the saved B37 tree at `399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa`. FRA was freshly obtained at that fixed ref using the GitHub file connector. No later live head is asserted. Filename/tree navigation is not a full-repository proof audit.

For the primary papers, the ledger records actual web versions and selected complete sections, not a full-paper reading or full raw-PDF identity. The bounded ADC reading is Appendix A.1–A.2, displayed lines 1404–1486. For EGPS, §6 lines 1774–1933 were read completely, and the FK tree statement at lines 555–569 was read for law comparison; its linked proof was not adopted or separately audited. No complete copyrighted primary text is included in this manuscript or the publication-intended ledger.

HM5–9 are a direct switching identity and normalization check, with their standard mechanism credited to RM/OQ ancestry. The author independently found the failed higher-visit replacement and the finite tree calculation. Root proposed the high-moment research question, received the provisional obstruction, and requested explicit root labels, scope limits and branch decorations before this checkpoint was written. That is formative discussion and scope checking; root is not assigned an independent review of this note. Scale supplied only a bounded already-read source-location response: no known same-law p>2 formula among its read inputs. Scale supplied no proof or repair. The native author's prior LR authorship and SC/BAC/JPA/DRC/HSA reviews add no new review vote here. No review of this checkpoint is yet asserted.

All new writes are scratch-only. Python was used solely through `uv run --no-project python` for byte identities, tree bindings and provenance metadata. No mathematical program, checker, enumeration, simulation, symbolic package or received helper was run. One guessed local manuscript filename did not exist during navigation; that failed read supplied no evidence. One combined source display was truncated; critical-rooted-exhaustion was then displayed separately in full and the exact KS review section was separately displayed. Only the stated completed ranges receive reading credit. The originals and every other unit remain unchanged. The critical non-Gaussian amplitude and complete conformal scaling-limit problem remain open.
