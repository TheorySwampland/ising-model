# Complete independent review: stopped-core capacity and the odd-union remainder

> 第81批采用记录（2026-10-08 UTC）：这是 SPC 的一份完整独立非作者审稿，新增独审票为一。审者既往 PC/NI 等角色不产生新的祖先审稿票；其本次 DSS 完整有限证明阅读不回填作者或 root 的旧范围。下面冻结审稿逐字不变，见 [采用记录](../input/stopped-core-capacity-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. Authors of SPC: **coordinating root and retained_profile_continuation**. This review was assigned after the mathematical manuscript and its safe metadata v2 were frozen. I did not read or contribute to the SPC proof before that freeze. I authored the earlier PC71 checkpoint; its contribution is credited and its elementary argument is reconstructed below. That historical role does not supply an independent review of PC71 or make either SPC author an independent reviewer.

**Decision: PASS for SPC1–SPC16 and the stated ordered critical application, with the explicitly adopted SP/NP current-localization inputs. No mandatory mathematical correction was found.** The result is a finite capacity charge to an actual original-graph hard-spin predictor, followed by an exact shared-current comparison with an unpaid additional intersection event. It does not prove a positive stopped capture, a positive native or thermal response, or the original non-Gaussian conformal scaling limit.

## 1. Exactly reviewed objects and reading scope

I fetched and read all four safe author objects in full, independently computed UTF-8 byte counts, LF counts, SHA-256 and Git blob identities, and matched every supplied field. The mathematical body is unchanged from its 15:50:40 UTC author freeze; the supplied safe metadata v2 was frozen at 16:00:16 UTC and the authors report all four readbacks at 16:00:33 UTC.

| Author object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| stopped-core-capacity-and-odd-union-remainder.md | 21,555 / 242 | f7c5d31db090e4e99f1fe4b151dccbcbcf8d412375c3e881dfa231fc445987ab | f757b0a7949629ea822967898bc2ccc7554be812 |
| safe source-identities.json v2 | 32,462 / 795 | 9346c1ed952b259783a68435402c6653dc45c9a662a315de8b25dc7ec576eb5a | 098df4c048068e320c46661beea41106802eb40d |
| identity-protocol.json v2 | 6,203 / 54 | 54ff83b74e533f813d0b9320b1fb2302de7126bbd54ef1af285e71fb948eeadf | e6f731c2505fd88659f64afdc4a3b650441be745 |
| frozen-v2.json | 3,602 / 70 | 46158d8974f57cf342cfc4393ee66a2d5a106c70d38a4e041b3735cf2bda71f2 | 78c6e7954c56330c32d5b4528ef55c4f612d0ab0 |

The author protocol, including its embedded helper string, was read and hashed as data, never executed. I did not fetch or archive the superseded v1 ledger containing a long primary return. I did not execute numerical programs, access the failed filesystem, alter an author object, or change repository paths, trees, commits, refs, peer files or Forum messages. The review package uses only new orphan blobs.

The accompanying ledger records immutable paths or exact orphan identities and separates fresh full reading, fresh partial reading, historical reading and identity verification. Fresh full source readings were SP278, its complete P21 review239, PC71, RG184, CAP174, NI260, NI review245, NA review109 and the earlier P21 locator ledger198. Fresh partial readings were NP1–280 and 458–532; NP review1–145 and 205–278; NA1–182; NPR1–194 and 555–572; NW source locator151–193; and the later credit check SR234–252. Every complete source string was fetched and hashed, including unread portions, but that is not a claim to have read those portions.

The finite NA comparison needed here ends within the actually read finite part. Its later strict-exponent occupation consequences are not premises. NP's two-hub body is not a premise or a new complete reading. The P21 review's discussion of other P21 manuscripts does not turn them into fresh SPC inputs. The fourteen listed sources and the bounded SR credit check do not constitute a fresh audit of every HP, NS, SV or current-finiteness ancestor.

I directly reopened official [DSS v3](https://arxiv.org/html/2107.09243v3): the version line 24, finite setup45–84, complete Theorem1.1/Lemma2.1 proof115–262, both Corollary1.3 proofs263–286, and the field-ray counterexample309–317. The finite induction and its comparison lemma were actually read; this is a new scope beyond the authors' recorded reading. It is not a whole-paper reading. Only version, URL, retrieval references, capture/read ranges and return identities are retained, without long primary text or a purported complete HTML/PDF hash.

My earlier NI independent review, DO/NG author-side work, AS/UT reviews and PC71 authorship keep their historical roles. They are not additional independent votes for any ancestor or for this new review. The adopted critical current-finiteness theorem retains its original credited proof chain rather than acquiring a new primary-proof certification here.

## 2. SPC1–SPC3: models, normalizers and the actual stopping law

For a finite graph with finite uniform \(J>0\), the vacuum integer-current partition is
\[
 Z_G=\sum_{\partial n=\varnothing}\prod_e J^{n_e}/n_e!.
\]
It equals the spin partition divided by \(2^{|\mathcal V|}\), and includes all \(\cosh J\) factors. This convention matters in SPC13. A vertex deletion removes the corresponding source coefficients and extends correlations by zero there. An edge deletion retains all vertices and every coefficient. The positive source gives \(V=w^{\mathsf T}g_Gw>0\), including sources with zero entries or in different graph components.

Summing SPC2 first over each current gives
\[
 \sum_{n_1:\partial n_1=a\triangle b}\omega(n_1)=Z_Gg_G(a,b),
 \qquad \sum_{\partial n_2=\varnothing}\omega(n_2)=Z_G.
\]
The endpoint marginal is therefore \(w_aw_bg_G(a,b)/V\), and summing it gives one. Zero-correlation endpoint pairs have zero mass. When \(a=b\), the parity source is empty but the physical marked root remains. No conditioning on distinct source labels is introduced.

The stopped law \(\mu\) is the pushforward of this same sourced-plus-vacuum law through SP's fixed common query rule. Both parity vectors are updated on the same queried edge. The graph \(H_\beta\), exposed core \(A_\beta\), queried set \(F_\beta\), and active pool \(D_\beta\) are the actual SP objects. In particular every queried edge has an endpoint in \(A_\beta\), giving the genuine graph inclusion \(G\setminus A_\beta\subset H_\beta\).

I checked SP's finite conditional remainder, padding and one-sided thinning arguments against the full source and its complete existing review. They give exactly
\[
 \delta\ge pE_\mu q_\beta,\qquad
 E_\mu\mathscr P_{H_\beta}(A_\beta)/V\le\delta,\qquad p=\tanh^2J.
\]
The second statement follows by projection onto the actual padded observer inside the same \(H_\beta\). Its spin measure is not changed to the original \(G\). Empty active pools have cone supremum zero, and isolated repeated roots remain in the specified branches. The original independent spin sample in \(\mathscr P_G(A_\beta)\) is separate from the current sample; geometric metadata do not select its spins.

The displayed posterior squared norm is its variance because the unconditional zero-field target has mean zero. Revealing a target spin does not remove its source coefficient. Positive-cone denominators are positive for nonzero trials by finite spin support, even if the actual remaining graph is disconnected.

## 3. SPC4–SPC6: the deterministic DSS capacity charge

For a nonempty finite \(B\), the covariance Gram matrix on \(B\) is strictly positive: a nonzero linear combination of spins cannot vanish on every configuration when all finite spin patterns have positive mass. The positive unit simplex is compact, so its energy minimum is attained. Also \(u^{\mathsf T}g_Gu\ge\sum_z u_z^2\ge1/|B|\), giving \({\rm cap}_G(B)\le|B|\). The empty set is assigned zero without a minimizer.

Capacity is monotone in the allowed set. For two disjoint pieces of capacities \(c_1,c_2>0\), split a positive unit trial into masses \(x,1-x\). Nonnegative cross-correlations give energy at least
\[
 x^2/c_1+(1-x)^2/c_2\ge1/(c_1+c_2).
\]
Taking the minimum proves subadditivity; overlapping sets are first made disjoint, and empty pieces are treated directly. This is a positive-cone capacity, without covariance-inverse sign assumptions.

For SPC5, fix a pin pattern on \(K\). At each remaining site the induced model on \(G\setminus K\) has the original pair couplings and a finite real field \(\sum_{y\in K}J_{xy}\sigma_y\). DSS Corollary1.3 applies to every such signed field. Thus, for \(z\notin K\),
\[
 E_G\operatorname{Cov}_G(X_w,\sigma_z\mid\sigma_K)
 \le \sum_{x\notin K}w_xg_{G\setminus K}(x,z)=F_{G\setminus K}(z).
\]
Multiplication by \(w_x\ge0\) is essential. The pinned terms have zero conditional covariance.

Total covariance and the tower property now yield
\[
 \operatorname{Cov}_G(R_K,\sigma_z)
 =F_G(z)-E_G\operatorname{Cov}_G(X_w,\sigma_z\mid\sigma_K)
 \ge F_G(z)-F_{G\setminus K}(z).
\]
For \(z\in K\), the conditional covariance is zero and the deleted potential is zero, so equality holds. This checks all target/pin overlaps. Neither a Loewner order nor monotonicity along a field ray is used. The primary's field-ray counterexample therefore causes no conflict.

If all removed edges touch \(K\), the graph \(G\setminus K\) embeds in \(H\), with missing-site coefficients treated by zero extension. Entrywise GKS and positivity of \(w\) imply \(F_{G\setminus K}\le F_H\). On \(B_H=\{F_H<h/2\}\cap U\), where \(F_G\ge h>0\), SPC5 gives \(\operatorname{Cov}(R_K,\sigma_z)\ge h/2\).

For every positive unit trial \(u\) on that bad set, covariance Cauchy–Schwarz gives
\[
 h^2/4\le\mathscr P_G(K)\,u^{\mathsf T}g_Gu.
\]
Taking the minimizing trial, or rearranging before taking the minimum, proves \({\rm cap}_G(B_H)\le4\mathscr P_G(K)/h^2\). If \(\mathscr P_G(K)=0\), this forces the bad set to be empty. No bound for a random pin set has been inserted into the deterministic argument.

## 4. SPC7–SPC8: actual remaining potential and the unpaid predictor

For each actual record, take \(K=A_\beta\), \(H=H_\beta\), \(D=D_\beta\cap U\). On \(D\setminus B_\beta\), the actual remaining-graph potential is at least \(h/2\). A positive minimizing trial for its original-\(G\) capacity has \(H_\beta\)-energy no larger than its \(G\)-energy. It is a legal trial in the original SP cone. Consequently
\[
 q_\beta\ge\frac{h^2}{4V}{\rm cap}_G(D\setminus B_\beta)
 \ge\frac{h^2}{4V}{\rm cap}_G(D)-\frac{\mathscr P_G(A_\beta)}V.
\]
The second step uses subadditivity, monotonicity of capacity and SPC6. If the good set is empty, the nonpositive right-hand difference is still a valid lower bound. No covariance from \(G\) replaces the potential \(F_{H_\beta}\); it bounds only the positive trial's denominator after the potential threshold has been paid.

Averaging under the unchanged \(\mu\), with the original \(V\), gives
\[
 \delta+p b_G\ge p\kappa_U/4,\qquad
 b_G=E_\mu\mathscr P_G(A_\beta)/V,\quad
 \kappa_U=h^2E_\mu{\rm cap}_G(D_\beta\cap U)/V.
\]
All four constants \(1/4\), \(p\), \(h^2\) and \(V^{-1}\) are correct. This does improve the form of the earlier PC71 charge: its cardinality payment carried a factor \(h/\min_Uw\); the new charge keeps the original-graph posterior energy instead. The proof does not show that this new charge is small.

The already paid \(\mathscr P_{H_\beta}(A_\beta)\) and the new \(\mathscr P_G(A_\beta)\) use different spin laws. Projection contraction cannot compare them across those laws. Likewise the old one-current native estimate controls the random set \(S\), not every stopped set. These are substantive limits of the result rather than omissions in its stated theorem.

## 5. SPC9: the four sets and the finite inclusion obstruction

The single-current odd component \(S\), the rooted connected component \(T\) of the union of both odd graphs, and the complete positive-union component \(C\) satisfy \(S\subset T\subset C\). Alternating connections in the union can attach odd cycles that neither individual root component contains.

For the actual query trace, every newly exposed odd edge joins its endpoint to the current exposed charged component. Induction from the physical marks gives \(A_\beta\subset T\). A zero parity on an edge creates no new exposed odd-core vertex. At repeated marks the initial exposed root remains even if no edge is queried. This proves the other inclusion in SPC9 without identifying the stopping record with a completed odd graph.

I checked the square-with-tail example directly. Its five listed lattice sites have exactly the five stated nearest-neighbor edges. The count assignment has boundaries \(a\triangle b,\varnothing\), with finite mass
\[
 w_aw_bJ^5/(VZ_G^2)>0
\]
for the specified ordered marks when \(w_aw_b>0\). It is valid at \(J=\beta_c\), without computing that number.

With the given deterministic orders, the first two queries leave the first-color charges at \(a,b\) and second-color charges at \(v,x\). The third query closes the first color; the fourth moves the second charge from \(v\) to \(u\); the fifth closes \(u,x\). Thus the query sequence is exactly \(av,ax,ab,vu,ux\), and all five sites are exposed. The first current's odd component is only \(\{a,b\}\). This disproves the pointwise inclusion \(A_\beta\subset S\).

It does not disprove an averaged prediction inequality, assert a uniform probability at growing scales, or supply an infinite critical counterexample. No enumeration or simulation was needed for this finite analytic check.

## 6. SPC10–SPC12: the shared-current law and its excess event

Condition on a feasible complete odd-union record \(\mathcal R\). Both crossing parities from \(T\) are zero, and the internal parity boundaries are \(a\triangle b,\varnothing\). Factoring the original edge weights therefore leaves independent vacuum currents on \(D=G\setminus T\) and independent even-truncated Poisson crossing counts, separately in the two colors. Their external integer values were not part of the conditioned record. This conditional statement is stronger than merely knowing that a set is connected.

The new current \(n_3\) and its ordered source pair are genuinely independent before conditioning. The exact joint mass is SPC10, with denominator \(V^2Z_G^3\). Its three current/source sums are \(VZ_G,Z_G,VZ_G\), so total mass is one. The same actual \(n_1\) is used both in \(T\) and in \(K_{13}\). There is no product law for these two geometries.

Because \(a\in T\), the meeting event \(\{a\in K_{13}\}\) is a subset of the hit event \(\{K_{13}\cap T\ne\varnothing\}\). Integrating out the unchanged independent vacuum \(n_2\) leaves the exact two-sourced-current physical meeting law. The adopted all-label switching formula identifies its probability with \(\delta\). Hence the disjoint decomposition is exactly
\[
 E\rho_T=\delta+\varepsilon_T,\qquad
 \varepsilon_T=P(K_{13}\cap T\ne\varnothing,\ a\notin K_{13}).
\]
Both probabilities retain \(a=b\), \(c=d\), and cross-pair coincidences. In particular parity cancellation does not erase a physical meeting mark. This is not the probability of intersection of two independently augmented components.

The excess is nonnegative and \(\delta+\varepsilon_T\le1\). It measures the precise additional event introduced by replacing the old single-current native set by the complete two-color odd union. Nothing in the decomposition bounds that excess by a vanishing function of \(\delta\).

## 7. SPC13: the finite partition calculation, including every factor

Write \(D_0=D\setminus K\). In terms of the high-temperature even-subgraph partition \(\mathcal Z\), insertion of a vertex \(v\) has ratio
\[
 \mathcal Z(A\cup\{v\})/\mathcal Z(A)
 =\sum_{\substack{B\subset N(v)\cap A\\ |B|\ {\rm even}}}
       \left(\prod_{x\in B}\tanh J_{vx}\right)E_A\sigma_B .
\]
Every term is nonnegative and the ratio increases when the base graph is enlarged, by GKS and the added nonnegative terms. Iterating over \(T\) compares bases \(D_0\) and \(D_0\cup K\). It gives
\[
 R_{\rm ev}(T,K)=
 \frac{\mathcal Z(G)\mathcal Z(D_0)}
      {\mathcal Z(D)\mathcal Z(G\setminus K)}\ge1.
\]
This is the finite NA input actually needed here, reconstructed from its original finite proof. It does not use NA's strict-power applications.

Returning to the integer-current partition multiplies each \(\mathcal Z\) by its edge \(\cosh J\) factors. In the ratio \(r_G(K)/r_D(K)\), all cancel except those on \(K\leftrightarrow T\), giving exactly
\[
 a_T(K)=b_T(K)/R_{\rm ev}(T,K),\qquad
 b_T(K)=\prod_{e:K\leftrightarrow T}\operatorname{sech}J,\qquad
 0<a_T\le b_T\le1.
\]
Confusing the two partition conventions would lose the essential \(b_T\) factor.

For \(V_D>0\), a complete augmented inside record \(R\) in \(D\) has probability
\[
 \mathcal A_D(R)=\frac{I_w(R)}{V_D}\,r_D(K)^2.
\]
The independent original-\(G\) augmented record with \(K\subset D\) has probability \(I_w(R)r_G(K)^2/V=s\mathcal A_D(R)a_T(K)^2\), with \(s=V_D/V\le1\). Summing these complete records is the avoidance probability \(1-h(T)\).

For avoidance by \(K_{13}\), the conditional exterior vacuum \(n_1\) contributes \(Z_{D\setminus K}/Z_D\); the independent full-domain current \(n_3\) contributes \(Z_{G\setminus K}/Z_G\). The conditioned even \(n_1\)-counts across \(K\leftrightarrow T\) must be zero, at probability \(b_T(K)\). Both currents must also be zero on the remaining boundary of \(K\). Exchanging the two internal color labels puts the sourced color first without changing its internal product weight. The complete weight is therefore
\[
 \frac{I_w(R)}V r_D(K)r_G(K)b_T(K)
 =s\mathcal A_D(R)a_T(K)b_T(K).
\]
This explicitly verifies the source coefficient and both distinct exterior normalizers. The conditioned second current \(n_2\) integrates to one. It contributes no further power of \(a_T\), \(b_T\), or \(r_D\).

Consequently
\[
 1-h=sE a_T^2,\qquad 1-\rho_T=sE(a_Tb_T).
\]
Cauchy–Schwarz and \(b_T\le1\) give
\[
 (1-\rho_T)^2\le s^2(Ea_T^2)(Eb_T^2)
 \le s(1-h)\le1-h,
\]
so \(h\le2\rho_T-\rho_T^2\). The precise conditional law may depend on the full parity record, but these avoidance weights depend only on its \(T\); no additional averaging assumption is needed.

If \(V_D=0\), positivity of \(w\), nonnegative correlations and unit diagonal imply that all positive source coefficients lie in \(T\). Every full source pair then has its marks in \(T\), so \(h=\rho_T=1\). The deleted augmented experiment is not defined in this branch, and no division by \(V_D\) is taken. Empty products and repeated inside marks are covered by the same finite formulas when \(V_D>0\).

The calculation rejects an unjustified extra partition factor in this particular conditional law. It does not rule out every stronger inequality obtainable by a different argument.

## 8. SPC14–SPC15: the original predictor and the exact remaining cost

For deterministic \(T\), the adopted finite HP/NP identity bounds the full original-spin posterior by the independent augmented hit: \(\mathscr P_G(T)/V\le h(T)\). I reconstructed the used finite source statement from NP and its corresponding review: the difference is a sum of conditional partition-ratio variances with nonnegative endpoint coefficients. It is a bound for the full predictor, not just its optimal linear projection.

Since \(A_\beta\subset T\), projection contraction inside the same original \(G\) gives \(\mathscr P_G(A_\beta)\le\mathscr P_G(T)\). Concavity of \(x\mapsto2x-x^2\) on \([0,1]\), SPC12 and SPC13 imply
\[
 b_G\le E(2\rho_T-\rho_T^2)
 \le 2(\delta+\varepsilon_T)-(\delta+\varepsilon_T)^2
 \le2\delta+2\varepsilon_T.
\]
Every average has the same original first-pair marginal; the independent augmented law occurs only in the deterministic hit comparison, with its declared normalizer.

Substitution into SPC8 gives precisely both SPC15 inequalities. Replacing \(b_G\) by an upper bound increases the left-hand side, which is the required direction. No sign is lost in dropping the nonpositive square. The coefficient \(1+2p\) and the excess coefficient \(2p\) in the final coarse inequality are correct.

Thus the route requires quantitative control of the actual \(\varepsilon_T\), together with the relevant stopped-pool capacity. The fourth defect pays the smaller physical root-meeting event only. The statement neither assumes nor proves that the additional event is small.

## 9. Fixed-source outer limits and complete shared records

The infinite application uses the prescribed critical free state and the adopted fixed-source current constructions in SP and NP §7. Their finiteness input is retained explicitly. It is not inferred from a growing-source heuristic.

For clarity, the fixed-source transfer used there can be reconstructed as follows. For a finite path \(F\) with boundary \(a\triangle b\), a vacuum parity configuration has source-tilt factor
\[
 t^{\,|F|-2|\eta\cap F|}/g(a,b),\qquad t=\tanh J.
\]
At fixed marks it is bounded, and \(g(a,b)\ge t^{|F|}>0\). Toggling the finitely many path parities and resampling their parity-conditioned counts produces the sourced current. Starting from the adopted finite-component double vacuum, bounded changes of law preserve probability-one finiteness and changing finitely many edges joins only finitely many finite components. Two independent fixed-path changes similarly handle a pair of sourced currents. This explains the source transfer, without claiming a new proof of the underlying critical double-vacuum theorem.

At fixed marks, each relevant pair component \(C_{12}\) and \(K_{13}\) is finite almost surely. They share \(n_1\), but their escape probability outside a localization box is at most the sum of their individual escape probabilities. No independence is needed for that union bound. The component of \(n_1+n_2+n_3\) need not be proved finite.

Inside a fixed localization box, retain enough finite edge data to distinguish zero, positive even and odd counts in the shared current, together with the other colors' required support and parity. This finite alphabet determines the relevant local laws and boundary-closure events. On simultaneous localization, it determines \(T\), the actual finite query trace, \(A_\beta\), and both events in SPC11. The fixed orders are chosen consistently before the outer exhaustion; possible queried zero edges lie in a finite neighbor enlargement of the exposed component.

Local finite-alphabet convergence together with the pairwise localization tails yields convergence of these complete geometric records and bounded event probabilities. This justifies SPC12's exact event identity in the limiting shared-current law. It does not replace that law by independent copies of its two projections.

For a fixed finite pin set, finite-spin atom convergence and strictly positive limiting atom probabilities pass its full predictor. For a fixed finite trace, deleting its finite edge set is the same bounded positive local change of spin density in sufficiently large outer boxes; the selected free deleted-graph covariances and pin marginals converge. On a localization box there are only finitely many relevant traces and pin sets. The normalized posterior energies are bounded by one, so the record truncation and the finite-spin limits pass the averaged statements.

Capacity on a fixed finite window is continuous in its positive covariance Gram matrix: the energy functions converge uniformly on a compact simplex and their minima stay positive. For a limiting potential threshold \(h>0\), the author's \(h_L=\min(h,\min_UF_{G_L})\) is eventually positive and tends to \(h\). This passes SPC8 and the bounded consequences SPC14–SPC15 without needing convergence of a strict bad-set indicator. After the limit, SPC5 can also be proved directly by fixed pins and source truncation and then applied to the actual bad set.

No infinite-volume partition \(Z_G\) is introduced. The partition quotient identities are finite; the bounded comparison and actual event probabilities are the objects that pass.

## 10. Full summable sources and SPC16

At each fixed real \(R>0\), the full Gaussian \(w\) is in \(\ell^1(\mathbb Z^3)\). Restricting both ordered source marks to a cutoff gives exactly the conditioned pair marginal, of mass \(V_{w^{(L)}}/V_w\). Its total variation from the full pair law is therefore \(1-V_{w^{(L)}}/V_w\). For two independently selected pairs, the distance is at most twice that number; the conditional current kernels stay unchanged. Taking any of the shared-current records cannot increase it.

The deterministic configuration bound
\[
 \|X_w-X_{w^{(L)}}\|_\infty\le\sum_{x\notin\Lambda_L}w_x
\]
passes target second and fourth moments, potentials and all fixed-record projected energies. Conditional expectations are contractions, uniformly over the chosen pin set. Combining that target convergence with the source-mixture total variation passes the averaged quantities with the original normalization. Fixed \(R\) is essential; these bounds do not assert a uniform localization rate for marks moving to infinity.

For the actual full source, translation invariance and evenness of \(g\) give an absolutely convergent paired sum
\[
 F_G(z)=w_z\sum_yw_yg(y)\cosh(y\cdot z/R^2)\ge w_z\lambda_R.
\]
The Gaussian shifted sums are finite even though no summability of the unsmeared critical covariance is assumed. On \(\|z\|_\infty\le aR\), \(|z|_2^2\le3a^2R^2\), yielding \(h=e^{-3a^2/2}\lambda_R\) and exactly the factor \(e^{-3a^2}\lambda_R^2/V_R\) in SPC16.

This holds for every fixed real \(R>0\) and deterministic finite Gaussian window, without a strict exponent or same-SQ hypothesis. The later scale limit is taken only after fixed-source outer exhaustion and full-source restoration. A branch with \(\delta_R\to0\), if considered, remains the same specified branch; no existence or rate is asserted.

The cosh identity was already public as SR20 at commit **210aca4c025ef5a8908ce30d9deaacdd4933eeaa**, before the SPC mathematical freeze. The authors actually read it only afterward and recorded that credit in safe metadata v2. I independently fetched the complete exact SR file and read only LF234–252 for this credit. The rest of SR is not an SPC premise or a newly reviewed theorem. The original author chronology is preserved rather than retroactively changed.

## 11. Coverage, scope and final adoption decision

| Label | Independently verified content | Result |
|---|---|---|
| SPC1 | Integer-current convention, positive source and actual graph posterior | Pass |
| SPC2 | Ordered original sourced-plus-vacuum normalizer, physical repeats | Pass |
| SPC3 | Adopted original stopping/padding law and actual-\(H_\beta\) budget | Pass within the read SP input |
| SPC4 | Positive capacity, finite attainment and subadditivity | Pass |
| SPC5 | Arbitrary signed pins, deleted-graph DSS and total covariance | Pass |
| SPC6 | Deterministic bad-set charge, constant4 and empty branch | Pass |
| SPC7 | Actual potential threshold, legal positive trial and capacity loss | Pass |
| SPC8 | Same-law averaging and unpaid original predictor | Pass |
| SPC9 | All set inclusions and finite square-with-tail obstruction | Pass |
| SPC10 | Complete shared three-current source law and normalization | Pass |
| SPC11 | Conditional hit and actual excess event with repeated marks | Pass |
| SPC12 | Disjoint physical meeting decomposition, unchanged marginal | Pass |
| SPC13 | Both complete inside weights, even factor, Cauchy–Schwarz and cemetery | Pass |
| SPC14 | Full deterministic predictor bound, same-law projection and Jensen | Pass |
| SPC15 | Exact residual inequality and constants | Pass |
| SPC16 | Full real Gaussian potential, capacity normalization and ordered passage | Pass |

The work pays a deterministic comparison and identifies an actual additional event. It does not pay \(b_{G,R}\), \(\varepsilon_{T,R}\), or a positive lower bound for \(\kappa_{U_{R,a}}\). A single source point, a connected path, a positive continuum capacity under other assumptions, or full-component occupation cannot be inserted as the missing stopped-pool estimate. No Gaussian Schur deletion rule or old native-\(S\) budget is substituted for the actual experiment.

I support adoption of the unchanged mathematical v1 together with the supplied safe metadata v2 and this independent review. The source-scope distinctions, SR20 credit and remaining-gap statements above are part of the adoption boundary. They require no silent amendment of an author proof. The original non-Gaussian conformal scaling-limit problem remains open.
