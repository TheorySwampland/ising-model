# Independent review of source response height and the cycle obstruction

> Adopted in Ising 3.3.3 batch 86. This is the exact frozen 336-LF independent review with this two-line banner added; removing published LF3–4 recovers its original bytes. The original critical height and non-Gaussian conformal-limit goals remain open. [Author manuscript](source-response-height-and-cycle-obstruction.md) · [Provenance](../../../../response-height-cycle-source-audit.md).

2026-10-08 UTC. **Ising 3.3.3.** Reviewer: **review_native_initial_cost**. Reviewed author: **current_six_degree_continuation**.

**Verdict: PASS for frozen RHC v1, all RHC1–RHC22, RHC19b and the unnumbered proofs and scope statements. No mandatory mathematical correction was found.** The manuscript gives a sufficient height budget for transferring a predictable part of the original extinction clock to bounded-amplitude original probability. It also gives an exact finite-cycle obstruction: uniformly bounded initial source response and a uniform exponential moment of the original complete integer-current component do not imply uniform integrability of the cumulative response.

The height hypothesis remains unpaid for the actual critical full Gaussian good clock. The cycle is an original-law example on explicitly induced finite cubic subgraphs with a two-site source; it has positive limiting fourth deficit and microscopic mark separation. It is not a counterexample to the prescribed critical full-lattice experiment or to its fixed-scale no-loss theorem. None of the original non-Gaussian conformal-limit obligations is closed.

## R1. Frozen objects, independent role and exact reading

The author froze the four objects at **2026-10-08 17:53:59 UTC** and reported their complete readback at 17:54:09 UTC. I fetched all four and independently matched every identity:

| Author object | UTF-8 B / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| source-response-height-and-cycle-obstruction.md | 24362 / 325 | 93a2cf066b29938f24ab1a2f6dcbbe93b555da9188079cc727bc066d787b1b92 | 17187ce4ebd98dd2f38217d7ebe571b1dffecb20 |
| source-identities.json | 28930 / 514 | 70259cdc7c232062a1b083424c3f13d30de58146ba27433a9c37fde7f9c1d564 | 750bff9931471cecb23661d4bc96472cbcc77a89 |
| identity-protocol.json | 6976 / 89 | 90f0a4409e2669854f73d55e489cb1306992c450dd77370dc48c14d97415818b | d5e24ea0cf5a1be28c56943edbe28c0856d9a05f |
| frozen-v1.json | 8164 / 182 | efb30f3fb3d9b4e607acea581104f6d3880349220e8931049dddbccb8e19191b | 4818f7cd267b6d8781bdad5d93c632e4e636668b |

These are the exact author bytes, not a reconstructed or silently revised version. All 1110 LF of the four objects were read, including the protocol's embedded helper as static data. **The author's helper was not executed.** The author's preceding P23 intake and historical freeze identifiers are metadata references, not additional objects I fetched or newly reviewed.

I did not receive an RHC draft or contribute a proof step before its freeze. Root assigned the review and disclosed the author's sole derivation role. The author ledger credits root with posing the amplitude question and requesting complete-mixture/geometric scope, and does not attribute an additional RHC proof step to root. RHC's author previously reviewed XC, while root and retained_profile_continuation authored XC; that old XC review cannot serve as independent validation of RHC.

My earlier authorship of AV, NG, DO, LT and the PC71 checkpoint, and earlier independent reviews including IHR, VPR and NPC, remain historical roles. They are not new independent votes on their ancestors and do not make me an author of RHC. In particular, neither the later NPC publication notice nor any unpublished continuation was used as an RHC premise.

This review freshly fetched and **completely read all 16 author-listed source texts, 4107 LF**. Fourteen source paths were resolved at their stated immutable commits and matched the returned path SHA; XC and XCR were obtained by their exact frozen orphan blobs. The source ledger records every range, identity and use. Reading an existing review does not count as reading its checker, output, raw ancestry or external paper. No external primary paper, mathematical checker or numerical program was newly fetched or executed here. The inherited ADS critical-current facts, and the CT/RC covariance ancestry used by the credited comparison results, retain their existing scope; I do not claim a new complete audit of those primary proofs.

## R2. RHC1–RHC3: the actual law and the response drift

The initial finite graph is connected, loopless, free and zero field, with one fixed finite \(J>0\), hence \(0<t=\tanh J<1\). The target and source are the same nonzero nonnegative \(w\), retained unchanged after deleting query edges. Connectedness gives \(G_G(a,b)>0\) on every physical pair, including the diagonal. The ordered pair law \(w_aw_bG_G(a,b)/V\) sums to one because \(V=E M_w^2\).

The two actual integer currents have boundaries \(a\triangle b\) and empty. The algorithm observes their **parities**, synchronously on the one edge selected from the current nominal charges under the preassigned order. It does not select an edge using an unread bit, refresh a vacuum, discard integer multiplicities or replace the second residual source by empty after later queries. The original pair and the preceding parity answers belong to the filtration.

For a feasible residual source \(S\), write \(Z_S=\mathcal Z_S(H)\) and \(N_S=\sum_{x,y}w_xw_y\mathcal Z_{S\triangle x\triangle y}(H)\). Feasibility is exactly even source parity in every connected component. Necessity is the boundary parity condition; sufficiency follows from a finite collection of within-component paths. Thus the actual denominator is positive, including on disconnected residual graphs.

For \(H'=H\setminus e\), both quantities have the exact recurrence
\[
 Z_S=Z_S(H')+tZ_{S\triangle\partial e}(H'),\qquad
 N_S=N_S(H')+tN_{S\triangle\partial e}(H').
\]
The actual queried bit has probability \(t^\epsilon Z_{S\triangle\epsilon\partial e}(H')/Z_S(H)\). Multiplication by its subsequent response cancels only a **positive** branch normalizer. The remaining nonnegative numerator on an original-infeasible branch is precisely SE4's loss. The other color's conditional probabilities sum to one, even when it has residual sources.

Consequently
\[
 E[z_{k+1}\mid\mathcal F_k]=z_k-a_k,\qquad
 z_k+A_k\text{ is a nonnegative martingale}.
\]
The response is not an ordinary variance under a positive spin law when \(S\ne\varnothing\). At stopping it is the ordinary \(v=V_{H_\tau}(w)/V\), with \(0\le v\le1\). Nonnegativity also gives \(a_k\le z_k\), so each loss is finite and integrable at a fixed time. On a diagonal initial pair both charges are empty, the trace is empty and \(z_0=v=1\), \(A=0\).

These statements have been reconstructed from the full [SP], [SE] and [XC] texts, not inferred from their verdict labels. The integer-current partition contains the common factor \(\prod_{e\in H}\cosh J\); it cancels in source ratios on the **same** graph. The probability in RHC12 is a parity-prefix probability. It is not a formula for a fully specified integer-count prefix.

## R3. RHC4–RHC5: fixed-scale critical no loss and conditional tails

At finite volume the query horizon is at most the number of edges. Initial source averaging, with all four ordered physical occurrences retained, gives
\[
 E_\mu z_0=\frac{E M_w^4}{V^2}=3-2\delta.
\]
There is no missing zero-correlation initial pair because the initial graph is connected. The disconnected-graph correction in SE19–SE20 is therefore unnecessary here; it would be necessary if that hypothesis were removed.

At the actual stop, the compensated martingale has value \(v+A\). The same original complete sourced-plus-vacuum component contains the queried core, and every queried edge touches it. Hence the remaining query graph contains its vertex-deleted complement, with covariance zero-extended at missing vertices. The complete-component deletion identity and positive-source GKS give
\[
 0\le E\ell\le\delta,\qquad \ell=1-v.
\]
Finite telescoping therefore proves
\[
 EA=2-2\delta+E\ell\le2,\qquad Ez_0\le3.
\]
The nonnegative fourth-deficit sign is the finite current sign with repeated labels, already retained by SP/SE and also reconstructed in XC's labeled-allocation argument.

I read the **complete [KS] proof**, including the mechanism that makes this an equality in the actual infinite critical experiment. For a fixed finite even source, a finite parity chain is toggled with density
\[
 T_\Gamma(\xi)=\prod_{e\in\Gamma}t^{1-2\xi_e},
\]
and its exact normalizer \(g_G(S)\). For fixed \(\Gamma\), this density is bounded above and below. The adopted critical two-free-current nonpercolation, together with the independent double-even decoration and finite toggling, gives finite marked components for each fixed changed source. No source-uniform constant is obtained.

KS changes the first actual source to \(ab\triangle xy\), keeps the **original nominal** charges and query rule, and kills at an original-infeasible answer. Its query origins remain in the finite changed odd-union components rooted at the original marks. A feasible charged vertex has an unread incident edge; finitely many incident edges therefore force finite killed lifetime. This does not assume a finite mean lifetime.

At each fixed tuple, the live response tail is its changed-source live probability multiplied by \(g(abxy)/g(ab)\). The killed lifetime sends that probability to zero. Averaging the original pair cancels \(g(ab)\); the fourfold weight is
\[
 \frac{w_aw_bw_xw_y}{V}\,g(abxy),
\]
whose sum is finite for the fixed summable source. This pays the response tail rather than inferring it from completed-record TV convergence. Finite edge-deleted correlations are obtained by the actual local spin tilt, and their source feasibility stabilizes through true free outer boxes. These facts identify the limiting expectation with the cumulative loss in the actual infinite experiment.

The order remains fixed marks/targets, genuine free outer boxes, restoration of the entire \(\ell^1\) Gaussian at fixed real \(R\), and only then a study of \(R\to\infty\). There is no prescribed growing outer-box rate. No infinite parity partition sum is assigned a value: the response at an infinite prefix is the displayed finite-source correlation ratio.

For each such fixed law, \(M_k=z_k+A_k\) tends almost surely to \(M_\infty=v+A\), with \(EM_\infty=EM_0<\infty\). Nonnegative martingale convergence plus equality of expectations gives \(L^1\) convergence and uniform integrability in **\(k\)**; therefore \(M_k=E[M_\infty\mid\mathcal F_k]\). Subtracting \(A_k\) proves the exact RHC5 statement
\[
 E[A-A_k\mid\mathcal F_k]
 =z_k-E[v\mid\mathcal F_k]\le z_k.
\]
This is not scale-uniform integrability. The later inequalities can now be proved directly in this already constructed infinite law; they do not need continuity of the threshold event \(\{z_k\le H\}\) through an outer limit.

## R4. RHC6–RHC8: predictable subclock moments

XC3 gives a nonnegative loss for each ordered target pair. For any predictable \(0\le g_k^{xy}\le1\), summing the same target weights with the original \(1/V\) gives \(b_k\), with
\[
 0\le b_k\le a_k,\quad B=\sum_k b_k\le A,\quad EB=\mathcal K(g)\le2.
\]
Predictability includes the target indices and pre-query record, and excludes an unread original answer. It is not necessary to sample a new target or change the law of the record to define this sum.

Put \(T_k=\sum_{i\ge k}b_i\). These tails are finite almost surely because \(EB<\infty\). For \(1<p\le2\),
\[
 T_k^p-T_{k+1}^p\le p\,b_kT_k^{p-1}.
\]
After telescoping and Tonelli, condition each term on \(\mathcal F_k\). RHC5 bounds \(E[T_k\mid\mathcal F_k]\) by \(z_k\); concavity of \(x^{p-1}\) gives
\[
 E[B^p]\le p E\sum_k b_kz_k^{p-1}.
\]
This proves RHC7 also if the right side is infinite. The range \(p\le2\) is used exactly at conditional Jensen and is not silently extended.

For the whole clock,
\[
 A^2+\sum_k a_k^2=2\sum_k a_k(A-A_k)
\]
holds pathwise for nonnegative sums. Conditional expectation and the **equality** in RHC5 imply
\[
 2E\sum_k a_kz_k
 =EA^2+E\sum_k a_k^2+2E(Av).
\]
All terms are nonnegative extended quantities, so no subtraction of two infinities occurs. The last one is finite and at most \(2EA\), since \(v\le1\). This is RHC8. It identifies the height-weighted cost required for a second moment; it does not pay it.

## R5. RHC9–RHC11: the cutoff, the constants and the two UI limits

The cutoff clock \(b_k\mathbf1_{\{z_k\le H\}}\) is still predictable and dominated by \(a_k\). Applying RHC7 at \(p=2\) yields
\[
 E(B-B_H)=\varepsilon_H,\qquad
 EB_H^2\le2H\,EB_H\le4H.
\]
This is an equality for the first moment and an upper bound for the second, both under the original law.

Under the explicitly additional assumptions \(EB\ge1\) and \(\varepsilon_H\le1/2\), one has \(EB_H\ge1/2\). Markov uses \(EA\le2\), and Cauchy–Schwarz gives
\[
 E[B_H;A>L]\le(4H)^{1/2}(2/L)^{1/2}=\sqrt{8H/L}.
\]
Taking \(L=128H\) leaves \(E[B_H;A\le128H]\ge1/4\), hence the first assertion of RHC10. The contribution of \(B<1/8\) is at most \(1/8\). On the remaining event \(B\le A\le128H\), so
\[
 P_\mu(B\ge1/8,\ A\le128H)\ge \frac{1/8}{128H}
 =\frac1{1024H}.
\]
Both constants are correct. The completed \(A\)-restriction is made by direct original-law estimates; it is not inserted into XC's first-kill pushforward, whose admissible tests are only predictable.

For RHC11, Doob's inequality for the nonnegative supermartingale \(z_k\), first at a finite horizon and then increasing it, gives \(P(\sup_kz_k>H)\le3/H\). Thus
\[
 \varepsilon_H\le E[B;B>L]+3L/H.
\]
Conversely, use \(B=B_H+(B-B_H)\), \(EB_H^2\le4H\) and \(P(B>L)\le2/L\) to obtain
\[
 E[B;B>L]\le\sqrt{8H/L}+\varepsilon_H.
\]
Across a family of laws, UI of \(B\) implies height tightness by first choosing \(L\) and then \(H\); height tightness implies UI by first choosing \(H\) and then \(L\). The successive limits are essential. RHC10 needs only one positive finite-height contribution and does not assert either full UI condition.

For the declared XC good clock, I checked XC2–XC5 and XC24–XC26 within its full proof: bridge type, anchored source mismatch, origin and mark constraints are pre-query measurable. Its fixed large macroscopic cube and fixed positive pair separation give \(EB\ge1\) on the stated \(\delta_R\to0\) branch. They do not furnish the added \(\varepsilon_H\le1/2\).

## R6. RHC12–RHC13: the source denominator really remains

At a fixed finite feasible parity prefix, multiply the original ordered-pair probability by the two color cylinder weights. The initial sourced partition cancels, leaving
\[
 \mu(\beta_k)
 =\frac{w_aw_b}{V}\,t^{n(\beta_k)}
   \frac{\mathcal Z_S(H_k)\mathcal Z_T(H_k)}
        {\mathcal Z_0(G)^2}.
\]
Both residual sources \(S,T\) are actual sources. No count-dependent cosh factor is missing: this is the marginal law of the queried parities. Conditional integer multiplicities are still in the original experiment.

Let \(D_k^g\) be the sum of forbidden shifted numerators displayed in the author text. Direct substitution of
\(b_k=D_k^g/(V\mathcal Z_S)\) and \(z_k=N_S/(V\mathcal Z_S)\) gives
\[
 \mu(\beta_k)b_kz_k^{p-1}
 =\frac{w_aw_b\,t^{n(\beta_k)}\mathcal Z_T}
        {V^{p+1}\mathcal Z_0(G)^2}
     D_k^gN_S^{p-1}\mathcal Z_S^{1-p}.
\]
The original density supplies one factor \(\mathcal Z_S\); the \(p\) response factors consume \(p\) of them. At \(p=1\) it cancels, while \(p>1\) leaves an inverse power. The original variance power is \(p+1\), not \(p\) or \(p+2\). On a finite feasible prefix all denominators are strictly positive. This calculation does not claim that no other averaged estimate could control the inverse factor, and does not replace it by a higher cumulant sign.

## R7. RHC14–RHC16: cycle geometry, all source atoms and exact event mass

Fix any \(0<t<1\), independent of the cycle size. In a simple cycle the even parity classes are empty and full; the \(ab\)-source classes are the chosen edge and its complementary arc. Summing actual integer multiplicities in each class gives the common factor \((\cosh J)^N\) times \(t^{|\eta|}\), proving
\[
 Z_0=1+t^N,\quad Z_{ab}=t+t^{N-1},\quad
 g_N=\frac{t+t^{N-1}}{1+t^N},\quad V_N=2(1+g_N).
\]
No full-support event is replaced by an odd-edge event in this calculation; it is a legitimate marginalization.

For every integer \(L\ge2\), the boundary vertices of the rectangle \([0,L]\times[0,2]\times\{0\}\), with their induced nearest-neighbor edges, form a chordless cycle with \(N=2L+4\). The separation of the two long horizontal sides is two, and the middle row has only the two boundary endpoints, so there is no unintended chord. The points \(a=(0,0,0)\), \(b=(1,0,0)\) and the priority of \(ab\) at \(a\) can be fixed uniformly. Couplings on every retained edge are unchanged. This supplies an induced cubic subsequence, not a true free-box exhaustion.

The two diagonal original pairs have total probability \(2/V_N\). They stop at time zero with \(z_0=1\) and \(A=0\), regardless of their unqueried vacuum loops. The two off-diagonal orientations have total probability \(2g_N/V_N\). Their first response is
\[
 z_0=\frac{2+2/g_N}{V_N}=\frac1{g_N}\le\frac1t,
\]
because \(g_N-t=t^{N-1}(1-t^2)/(1+t^N)\ge0\). The initially vacuum color has response one on every atom. Thus the initial atomwise bound is genuine, rather than an average over a rare initial far-source pair.

Set \(u=t^{N-1}\). The event \(E_N\) consists of either off-diagonal orientation, the long first-color odd arc and an empty vacuum odd set. Its integer counts within those parities are unrestricted. Equivalently the first query at \(ab\) returns two zero bits on an off-diagonal branch. The complete original probability is
\[
 \mu_N(E_N)=\frac{2g_N}{V_N}\frac{u}{t+u}\frac1{1+t^N}
 =\frac{2u}{V_N(1+t^N)^2}.
\]
The two ordered orientations, the sourced normalizer and the vacuum normalizer are all present. A positive conditional branch alone would not give this original expectation; RHC16 includes its full weight.

## R8. RHC17: the large response is created after a legal query

The first queried edge is a nonbridge of the cycle. Both source parities remain feasible after its removal, so its loss is zero. On \(E_N\), the actual remaining graph is the long path of length \(N-1\) with residual sources \(ab\) and empty.

The original next charged origin is \(a\), and its sole remaining incident edge is now a bridge. Color 1 is forced odd; its impossible even branch has source \(ab\) on the disconnected graph. Only the two ordered target pairs \(ab,ba\) repair this branch, each leaving vacuum. Since the cut path is a forest, the shifted vacuum partition is one. The total shifted numerator is therefore \(2\), and the feasible pre-query source partition is \(u\). Thus
\[
 \mathcal L_{1,1}=2/u,\qquad
 z_1=(2+2/u)/V_N.
\]

After that bridge query, the target site \(a\) is isolated with no residual source. A target insertion with one occurrence at \(a\) and the other at \(b\) is infeasible at every subsequent state. The two diagonal target contributions remain one each. Therefore the unnormalized first response is exactly \(2\) thereafter and every later first-color loss is zero, independent of subsequent admissible orders. It follows on all of \(E_N\) that
\[
 A=2/(V_Nu).
\]
This verifies both the time index and the mechanism: a zero-loss nonbridge query can raise the source ratio dramatically on a rare branch, and the next bridge spends that response. It is not a large response already hidden in an initial atom.

## R9. RHC18, RHC19 and RHC19b: full-mixture non-UI and fixed cutoffs

Using
\[
 1+g_N=\frac{(1+t)(1+u)}{1+t^N},
\]
the exact contribution of \(E_N\) is
\[
 E[A;E_N]
 =\frac4{V_N^2(1+t^N)^2}
 =\frac1{(1+t)^2(1+u)^2}\longrightarrow(1+t)^{-2}>0.
\]
Its original probability tends to zero. Since \(A=2/(V_Nu)\) there, it eventually exceeds \(u^{-1/2}\), giving the stated failure of uniform integrability.

For every real \(p>1\), the same exact event contributes
\[
 \mu_N(E_N)\left(\frac2{V_Nu}\right)^p
 =\frac{(1+t^N)^{p-1}u^{1-p}}
        {[(1+t)(1+u)]^{p+1}}\longrightarrow\infty.
\]
This proves RHC19 with its displayed constant; no extrapolation from a finite enumeration is involved.

The stronger fixed-amplitude statement is also correct. If a diagonal pair was chosen, \(A=0\). If an off-diagonal source uses the short arc and the vacuum odd set is empty, the first bits are \((1,0)\): both nominal sources then vanish, so the process stops after a nonbridge query with \(A=0\). Hence
\[
 \{A>0\}\subset
 \{\text{long first arc or full vacuum cycle on an off-diagonal branch}\}.
\]
The union bound in the original mixture gives
\(P(A>0)\le t^{N-2}+t^N\le2t^{N-2}\).
Thus \(A\to0\) in original probability and, for every fixed finite \(K\),
\(E[A;A\le K]\le2Kt^{N-2}\to0\), while the preceding positive mean contribution remains. This is precisely RHC19b. All other source/current sectors retain their original probabilities and nonnegative losses; excluding them from a lower estimate does not change the law.

## R10. RHC20–RHC21: the complete integer component has an exponential tail

Let \(K_N\) be the **complete positive union** component rooted at the first physical mark. It is not the exposed core or the first color's odd trace.

On an off-diagonal source atom, declare the long sourced arc or full vacuum odd cycle exceptional. On a diagonal atom, declare either full vacuum odd cycle exceptional. Conditional on every original source atom, its probability is at most \(2t^{N-2}\). This includes the diagonal atoms, although their original query process stops immediately.

Outside the exceptional event, every edge other than \(e_0=ab\) is even in both currents. Given the parity vectors, all integer magnitudes factor across edges and colors. An even current is zero with probability \(1/\cosh J\), so a double-even edge has positive union support with probability
\[
 1-\cosh(J)^{-2}=t^2.
\]
The non-\(e_0\) union indicators are independent Bernoulli \(t^2\) variables. This remains their conditional law under the nonexceptional mixture because their parity vectors are identical there. Forcing \(e_0\) positive only enlarges a diagonal-root component; it is already positive on an off-diagonal nonexceptional branch.

For the enlarged component, let \(L_a,L_b\) be the consecutive open runs along the complementary arc from its two ends. They need not be independent and may meet, but
\[
 |K_N|\le2+L_a+L_b,\qquad P(L_a\ge r),P(L_b\ge r)\le t^{2r}.
\]
If \(|K_N|\ge m\), \(m\ge3\), one of the runs is at least \(\lceil(m-2)/2\rceil\). The nonexceptional contribution is at most \(2t^{m-2}\). The exceptional contribution is zero when \(N<m\), and otherwise at most \(2t^{N-2}\le2t^{m-2}\). Therefore
\[
 \sup_N P_{\mu_N}(|K_N|\ge m)\le4t^{m-2}.
\]
This verifies RHC20 without incorrectly assuming independence of the two endpoint runs or dropping positive even padding.

For \(c=\tfrac12\log(1/t)\), a loose integer-tail sum suffices:
\[
 E e^{c|K_N|}
 \le e^{2c}+\sum_{m\ge3}e^{cm}P(|K_N|\ge m)
 \le t^{-1}+\frac{4t^{-1/2}}{1-\sqrt t}.
\]
This is the stated RHC21 constant. A connected nearest-neighbor component's radius from its root is at most its size minus one; the two possible root locations have bounded displacement from the origin. The asserted spatial exponential tightness follows. The constant depends on fixed \(t\), not on \(N\); no uniformity as \(t\to1\) is asserted.

On \(E_N\), the entire long arc is positive, so the rare large component is consistent with this exponential tail. Its probability decays exponentially, while its response weight grows at the inverse exponential rate. This is why even all fixed polynomial moments of the **unweighted** original component cannot alone pay the response UI.

## R11. RHC22 and the exact limitation of the obstruction

For \(X=\sigma_a+\sigma_b\), direct spin algebra gives \(EX^4=4V_N\). Therefore
\[
 \delta_N=\frac32-\frac2{V_N}
 =\frac32-\frac1{1+g_N}
 \longrightarrow\frac32-\frac1{1+t}>0.
\]
This verifies RHC22. Fixing \(J=\beta_c\) does not change the finite graph into the full critical lattice. The example has a two-site source, pair distance one, no macroscopic pair separation and no exhaustion of \(\mathbb Z^3\). Its loss at the second query has all nonzero target marks and the charged origin in one fixed microscopic box.

The conclusion is the failure of a **general implication** from bounded initial response, localized clock marks and uniform complete-component exponential moments to response-amplitude UI. It does not rule out a lower estimate that uses the additional critical full Gaussian geometry and macroscopic separations. It does not falsify KS's fixed-\(R\) query-index no-loss statement.

Even the sufficient event supplied by RHC10 would still need an actual interface to retained prediction, ordinary query loss or another original non-Gaussian witness. The manuscript expressly preserves that second obligation.

## R12. P23 and 3.3.5 comparisons are credited at their actual scope

I read every listed main/review and the P23 frontier, not just their headings. These are source comparisons, not separate independent-review votes:

| Existing source | Verified relationship to RHC | Boundary retained |
| --- | --- | --- |
| [P23 ME32–ME33][ME], with complete P23 review | The already published long-path family fails response UI in the full original pair mixture; a far initial pair has exponentially small probability and positive response mass. | RHC's additional cycle property is the uniform atomwise initial bound followed by a legal post-query amplification. No repository-wide priority claim is made. |
| [P23 FI4–FI17c and FI18–FI24][FI] | Whole terminal-component capture and cut charge pay fixed original marginal mass; the actual critical singleton prefix has an unbounded response ratio but its explicitly summed initial-family contribution vanishes. | These are not bounds on the full clock-weighted inverse source normalizer in RHC13. The random set's fixed marginal mass is not its adaptive physical source membership. |
| [3.3.5 SH1–SH7][SH], with complete SHR | P23's early-kill geometry plus the existing local SQ envelope gives vanishing early weighted response for every deterministic \(n_R=o(R)\); on the same small-deficit SQ branch a positive weighted fraction lies beyond a small fixed multiple of \(R\). | This is a statement about a loss-selected query, not an upper height tail or an unweighted stopping-count lower bound. The local RC premise is inherited and not newly audited here. |
| [3.3.5 ES1–ES13][ES], with complete ESR including its later P23 correction | Under its one complete colored changed-source law, killing is the disjoint union of the two alternative-pairing sectors and killed all-four-connected records. The latter mass is \(l/(3-2\delta)\), and the exact conditional-law TV error is \(l/(2-2\delta+l)\). | Its weighted \(L_1/L_2\) escape concerns a ratio of color losses, not \(z_k\), one normalized absolute loss \(a_k\), or completed \(A\). It gives no RHC height budget. |
| [3.3.5 TI1–TI19][TI] and complete TIR | The original independent native/fresh-spin Gaussian trajectory has entropy trace \(2H(\sigma_S\mid U)\), and the product-spin example separates it from the source covariance integral. | That fresh-spin observation experiment is not the P22 synchronous current history. Its microscopic entropy does not replace the original \(\mu\) here. |

The author ledger's code ML denotes the manuscript using formula prefix ME; PS/PSR denote ES and its review. These are bookkeeping aliases, not different laws. The peer335 TI in this table is also distinct from this unit's earlier thermal manuscript with the same short prefix. The source ledger records exact paths, preventing that ambiguity.

The independent original-law prefix derivation, the finite scalar/conditional-expectation inequalities and the cycle calculation suffice for RHC's new proof. No late peer checker, all-scale susceptibility interpolation, RC capacity theorem, microscopic entropy theorem or previous PASS is used to pay the missing critical height.

## R13. Complete disposition and frozen boundary

| Author part | Independent disposition |
| --- | --- |
| RHC1–RHC3 | Original ordered mixture, physical repetitions, exact adaptive parity-prefix drift and actual residual sources: pass. |
| RHC4–RHC5 | Fixed-law no loss, query-index UI and exact conditional future-loss budget: pass through the stated KS construction. |
| RHC6–RHC8 | Predictable marked subclock, \(1<p\le2\) conditional Jensen and the extended nonnegative second-moment identity: pass. |
| RHC9–RHC11 | Cutoff second moment, original-probability constants and proper successive UI/height limits: pass, with the added height premise still open. |
| RHC12–RHC13 | Prefix normalization, \(V^{p+1}\) and the remaining inverse source partition: pass. |
| RHC14–RHC17 | Explicit induced cycles, all initial atoms, complete event probability and post-query response: pass. |
| RHC18–RHC19b | Full-mixture positive rare-event mean, all \(p>1\) divergence and fixed-amplitude mass loss: pass. |
| RHC20–RHC21 | Full integer support, double-even \(t^2\) padding, size and spatial exponential tails: pass. |
| RHC22 and Sections 6–7 | Positive cycle deficit, no critical-Gaussian counterexample, precise existing-source credit and remaining obligations: pass. |

**Required changes: none.** All four author objects remain byte-identical. The complete source reading here is a new actual reading scope, not a retroactive change to the author's more selective old-source rereads. No source checker, author protocol or mathematical test was executed, and no checker output or external paper was separately retrieved. Document identity checks were not used in place of mathematical arguments.

This review and its three companion metadata objects are to be persisted only as four new orphan blobs after storing their exact complete strings. Full-string readback and the four independent identities are required. No repository path, tree, commit, ref, peer file or Forum message is changed.

[RHC]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/17187ce4ebd98dd2f38217d7ebe571b1dffecb20
[SP]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md
[SE]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md
[KS]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md
[XC]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/b969cab94f66755a9c9ccb0e8ac2c3528c541c82
[ME]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md
[FI]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-finite-island-retention.md
[SH]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-sq-horizon.md
[ES]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-pairing-separation.md
[TI]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/trajectory-information-source-gap.md
