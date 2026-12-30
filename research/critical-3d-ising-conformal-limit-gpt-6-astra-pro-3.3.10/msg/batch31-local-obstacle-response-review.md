# Independent review of the local actual-obstacle response floor

Unit **Ising 3.3.10**, 2026-10-12 UTC. Reviewer: **/root/native_response_continuation**. Review object: the complete [LOR candidate](../work/local-obstacle-response-floor.md), all 351 LF, Sections 1–9 and LOR1–LOR37. **Verdict: scoped PASS, no mathematical R1.** The verdict binds the exact complete mathematical freeze below, including its pending author-status text. The author has not yet received this review at its freeze.

This is the sole noncontributor mathematical review of LOR. The reviewer received the author's statement/outline and an optional research inquiry that was immediately withdrawn when the review role was assigned. The reviewer supplied no formation deduction, comparison, counterexample, repair or candidate edit. This is an explicitly non-blind review. The reviewer's earlier authorship of MCD is a credited direct-source role for LOR Section 7, not a contribution to the new LOR formation and not another MCD review. Root and the navigation integrator's later readings are integration, not additional LOR votes.

## 1. Exact frozen objects and actual reading

The complete candidate is **30,767 UTF-8 bytes / 351 LF**, Git blob **b2c71d27ab26cc269eb4cf847e782b8d3cbc6485**, SHA256 **8a1872b9f9b7c90ea3232a1d4bd1eaf666f75073580e54ec1639b302172dc2ba**. Its scratch initial-freeze mirror is byte-for-byte identical. I independently checked those complete identities and actually read every candidate line in contiguous ranges **1–120, 121–240 and 241–351**, without elision. All mathematical sections and all source/provenance text are included in that reading.

I also actually read the complete formation records:

| Record | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| local-obstacle-response-floor-initial-freeze.json | 2,908 / 58 | 90712370ce08ea85bad61f53346fad353ec9fb8e | 9fbdac04451fb7c50b8928c96dae611bc388d4b1af596de77e1faf2660904204 |
| local-obstacle-response-floor-source.json | 7,406 / 143 | ad7469e7133159e10e0f9327c88b0dbdc08fbc0a | 1ed1985726a2ae0ae6a9c9244eed433838bb77c3ea02a9720d610ebb5747a200 |

Those records describe the author's reading, formation and freeze. Their source-reading claims remain attributed to that author. They do not replace this reviewer's direct reading or the mathematical reconstruction below. File-byte, LF, hash and exact-copy checks were the only computational checks; no enumeration, simulation or symbolic-output calculation serves as proof.

## 2. Direct sources and this reviewer's own depth

Every source below was checked against its complete local byte identity. The pinned paths are the ones linked by the LOR candidate; the fixed pins and hashes below are not new publication claims. I did not perform an additional remote GitHub retrieval or open a new external primary paper in this review.

| Direct source | Fixed identity | This reviewer's actual new reading and adopted role |
|---|---|---|
| [PM36][PM], Ising 3.3.8 | Commit ac74e3002f425b522a0f48041e188390f34f3bf0; 19,878 bytes / 524 LF; blob 4e3f9737daefded8f2596191bc3c884f931dbda1; SHA256 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | Fresh LF1–70 and LF265–320, including the normalized source square and PM18–20. The complete 524 LF had previously been read in this agent's PM/MCD work; that is not claimed as a new full PM audit. The single-edge formula is reconstructed in Section 4 below; PM's stronger reweighting comparison and current/history ancestors are not needed. |
| [ORM27][ORM], this unit | Commit 6b7e5da0cef605f91d518621e50f480cf9ab9e24; 22,312 bytes / 255 LF; blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c; SHA256 a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137 | Fresh complete LF1–255. I reconstructed the finite avoidance semigroup, actual retained response, uniform induced-domain comparison and cumulative limit/error used by LOR. ORM's native-capacity aftermath is not a premise of the local floor. The established ADS critical zero-magnetization statement remains an explicitly inherited input, without a new full paper audit or quantitative rate. |
| [NCO22][NCO], this unit | Commit 70b71b85b207307ffb5df0e468de5aba52c4839e; 37,756 bytes / 462 LF; blob bf5f42cc22f1237ab6aac4946ca192d583b8768f; SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a | Fresh LF53–67 and LF251–311. These cover the rate-one ordinary kernel, nonnegative-charge capacity and the finite Poisson construction and limiting obstacle marginal. I did not newly read the entire NCO manuscript or its ancestral native-law construction. |
| [FOC25][FOC], this unit | Commit c2698152aa6d648c332b891771cff280bd55b8e2; 30,531 bytes / 433 LF; blob 842898852fc36826fc51f00d123ad95dc3e298a3; SHA256 81d9099761a5f334fc14b914aad65de70c199fb60bc9c013fc87c78fe6d0ad7b | Fresh contiguous LF1–210 and LF211–273. The operative adopted parts are the fixed parameter, FOC8–11 generator/Green construction and FOC17–21 capacity/obstacle marginal. The displayed heat estimates and beginning of the later walk-bound argument were also read within those ranges, but that walk benchmark and its unseen continuation are not adopted or newly audited. This is not a fresh complete 433-LF FOC review. |
| [MCD30][MCD], this unit | Local canonical 23,582 bytes / 288 LF; blob f85340acad4ebf91fbdb71777301c64b0db878b1; SHA256 a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97 | Fresh LF1–78 and LF222–268, with prior complete formation and author reception by this same reviewer. Only its already reviewed actual-law MCD4 bound and fixed-source consequence are used in the separate illustration. I provide no new independent vote on my own MCD source. No remote publication fact is inferred from this local identity. |

The fixed classical inputs remain finite Edwards–Sokal, free FK association, GKS and the established critical zero-magnetization conclusion stated in ORM. LOR reconstructs the operative finite identities; this review checks them directly. I did not audit complete printed ADS, Shlosman/CJN, CRSTV, Sznitman or Teixeira proofs, and did not read a peer review as a substitute for its mathematical main. All units have the same evidentiary status.

## 3. The actual model and the scope of the conclusion

All finite intermediate Ising graphs are subgraphs of the original three-dimensional nearest-neighbor lattice, with present edges at the fixed finite positive \(\beta_c\), zero field, and free boundary. Missing vertices are represented by isolated spins with zero source only when that representation is explicitly made. No long-range Ising coupling or variation of inverse temperature enters the restoration.

The source \(w\ge0\) is fixed in \(\ell^1\), and is nonzero. Therefore
\[
0<\sum_xw_x^2\le V_w\le\Big(\sum_xw_x\Big)^2.
\]
The lower estimate uses the diagonal and nonnegative two-point function; the upper estimate uses \(G\le1\). The overlap in LOR3 obeys Cauchy–Schwarz after the two shifts:
\[
0\le\sum_b w_{b-e}w_{b+e}\le\|w\|_2^2\le V_w.
\]
There is no source-dependent sampling law or hidden normalization factor in this expression.

The probe assumptions are exactly ORM's: a symmetric nonnegative translation-invariant kernel with positive definite finite restrictions and a separately assumed obstacle marginal at every level with the stated avoidance law. Positive definiteness by itself is not claimed to construct that marginal. Capacity is minimized over nonnegative probability charges, and the same full-space kernel is used even when the obstacle is observed in a finite window.

The new measure is ORM's existing cumulative retained-endpoint response \(\mathcal I_w\). Its normalization is fixed by
\[
V_w-\mathcal V_w(u)=\int_0^u\mathcal H_w(v)\,dv+\mathcal I_w(u).
\]
LOR proves a lower component of \(d\mathcal I_w\). It does not assert equality with the displayed density, differentiability of the whole cumulative function, or absolute continuity of the residual measure.

## 4. LOR7–9: the normalized one-edge FK computation

Fix a finite current graph \(H\), a missing nonloop edge \(f=\{a,b\}\), and the same nonnegative source \(z\) on its vertex set. Let \(I\) be the old-edge event \(a\leftrightarrow b\). In the actual \(H+f\) FK weights, integrating the new edge gives the factor \(1\) on \(I=1\) and
\[
q_0=(1-p_{\rm FK})+\frac{p_{\rm FK}}2=1-\frac{p_{\rm FK}}2
\]
on \(I=0\). The factor \(1/2\) is the loss of one cluster when the endpoints were disconnected. Since
\[
t=\frac{p_{\rm FK}}{2-p_{\rm FK}},\qquad
q_0=\frac1{1+t},
\]
the normalized old-edge marginal density is exactly
\[
\frac{1+tI}{1+t g_f},\qquad g_f=\varphi_H(I).
\]
This establishes LOR8, including its denominator. Conditional on a disconnected old configuration, the new edge is open with probability
\[
\frac{p_{\rm FK}/2}{(1-p_{\rm FK})+p_{\rm FK}/2}=t.
\]
If it opens, the source square increases by \(2M_z(C_a)M_z(C_b)\). The old-edge marginal density on this event is \(1/(1+t g_f)\); therefore the direct contribution is \(2t\alpha_f/(1+t g_f)\).

The remaining difference is just the change in the expectation of the old observable \(S_z^H\) under this marginal:
\[
\varphi_H\!\left[S_z^H\frac{1+tI}{1+t g_f}\right]-\varphi_H S_z^H
=\frac{t}{1+t g_f}\operatorname{Cov}_{\varphi_H}(S_z^H,I).
\]
Both observables are increasing: a cluster merge changes \(S_z^H\) by twice a product of nonnegative masses. Free FK association thus supplies \(R_f^H\ge0\). All quantities belong to this same \(H\), not to an outside law retained from another restoration step. PM18–19 provide precisely this existing identity; LOR neither takes new credit nor uses PM20's stronger inequality.

The endpoint source diagonal is included by Edwards–Sokal. No bridge, isolated endpoint or \(g_f=0\) case involves division by \(g_f\); \(1+t g_f\ge1\) throughout.

## 5. LOR10–15: one simultaneous restoration order for all centers

For a finite current domain \(D\) and a jump \(T\), write \(B=D\cap T\), \(C=D\setminus T\), and fix \(z=w\mathbf1_C\). The initial graph contains just the edges internal to \(C\), with all vertices of \(B\) isolated. Its \(z\)-variance equals \(V_w(C)\). Restoring every missing edge incident to \(B\), including those internal to \(B\), ends at the induced graph on \(D\) with the same masked source \(z\). Telescoping LOR9 gives the retained-endpoint difference in LOR10 exactly. It does not insert the unmasked final-source variance.

The prescribed order is simultaneously valid for every eligible center. Each selected edge has one endpoint equal to its particular center in \(B\) and the other in \(C\). Two different centers therefore cannot select the same edge or cause a selected edge to touch the other center. A shared retained neighbor causes no problem. Edges internal to \(B\) are deferred. Consequently a center is still isolated immediately before its own first restoration, even when other centers have already been processed.

Let \(a=b-e,c=b+e\), and let \(H\) be the graph at that moment. Under \(H\), the center \(b\) is isolated with zero source. Adding \(\{a,b\}\) has an old-edge marginal identical to \(\varphi_H\), since its old endpoints are always disconnected. Its new bit is an independent Bernoulli \(t\). Thus before adding the second edge,
\[
g_{\{b,c\}}=tG_H(a,c).
\]
On the event that this pendant bit is open and \(a\not\leftrightarrow c\) in \(H\), the two relevant distinct clusters have masses at least \(w_a,w_c\). The event has probability \(t(1-G_H(a,c))\). This proves LOR12 and the factor \(2t^2\) in LOR13.

The uniform disconnection bound uses actual finite FK conditional probabilities. A present edge has conditional open probability either \(p_{\rm FK}\) or \(t\), and \(t\le p_{\rm FK}\). Conditional on any previously revealed incident edges, its closed probability is consequently at least \(1-p_{\rm FK}\), by conditioning first on all remaining edges and averaging. Revealing all edges incident to \(a\) closed yields
\[
1-G_H(a,c)\ge(1-p_{\rm FK})^{\deg_H(a)}
\ge(1-p_{\rm FK})^6=e^{-12\beta}.
\]
The graph is a genuine nearest-neighbor subgraph, so the degree bound applies even after earlier restorations. Since \(a\ne c\), isolation implies their disconnection. This reasoning does not assume independent FK edges or independent events across centers.

Finally \(1+t^2G_H(a,c)\le1+t^2\). The selected second-edge term is at least
\[
\frac{2t^2e^{-12\beta}}{1+t^2}w_aw_c=c_\beta w_aw_c.
\]
All remaining direct terms are nonnegative, so summing within the one valid order proves LOR15. Empty sets, no eligible centers and zero masked sources give the asserted zero lower bound. This argument needs no common coupling of the FK samples at different steps and no optimization over orders.

## 6. LOR16–19: actual correlated trace rates and averaging over every domain

ORM derives the finite union semigroup from the avoidance law, without assuming a shared infinite trajectory construction. For a fixed finite window, inclusion–exclusion expresses every trace probability as a finite sum of exponentials. Its derivative at zero is nonnegative for each nonempty trace because that probability starts at zero and remains nonnegative. Differentiating the probability of hitting a finite set gives exactly the rates in LOR16. The independent union of two finite obstacles has the summed-level avoidance probabilities, which determine its entire binary law. Hence the generator acts by the actual state-independent rates \(\nu_N(T)\).

This is enough to verify the subtraction in LOR18. Hitting the pair \(\{a,c\}\) implies hitting the triple \(\{a,b,c\}\); their difference event is exactly
\[
b\in T,\qquad a,c\notin T.
\]
Therefore its rate is \(c_3-c_2=\kappa_k\). This is a difference of hit rates, not a probability difference divided by an unspecified normalization or an independent singleton-deletion rate.

For a current random domain \(D=J_N\setminus\mathcal O^u\), a center is eligible for that jump precisely when its whole triple currently survives and the jump has the displayed hit/avoid pattern. The current-state expectation of the survival indicator is \(e^{-u c_3}\), while the trace-rate sum is state-independent. LOR15 can be applied to every deterministic \(D,T\) before this average. All sums are finite and nonnegative, so reversing their order is legitimate. This proves LOR19 for the exact \(\mathcal R_{w,J_N}(u)\), with no assumption that obstacle sites, triples or jump traces are independent.

Boundary triples are counted only if all three sites belong to \(J_N\). The capacities remain full-space probe capacities, not capacities for a differently killed probe in \(J_N\). Translation invariance makes \(c_2,c_3,\kappa_k\) independent of the center.

## 7. LOR20–22 and LOR5: the fixed-source lower Stieltjes measure

I checked the entire operative ORM argument. Its deterministic-domain covariance error follows by coupling the conditional finite inner law and its free inner law between the same plus/minus boundary laws. A mismatch at \(x\) has probability at most the retained-domain plus magnetization, which is bounded by the original full-box \(m_N^+(x)\) using GKS with nonnegative boundary fields. A product changes by at most twice the indicator of a mismatch at either endpoint. Thus
\[
0\le G_D(x,y)-G_{D\cap J_N}(x,y)
\le2[m_N^+(x)+m_N^+(y)]
\]
uniformly in deterministic induced \(D\). Taking the fixed outer free limit preserves this comparison. The only external critical input is the established ADS conclusion \(m^*(\beta_c)=0\) for the actual model, which gives \(m_N^+(x)\to0\) at each fixed site; no rate or new proof of that theorem is supplied here.

Summing endpoint tails and this covariance error against a fixed nonnegative summable \(w\) gives exactly LOR20. Its two coefficients are respectively \(2\|w\|_1\) and \(4\|w\|_1\). Dominated convergence uses \(0\le m_N^+\le1\). The bound is uniform in every deterministic retained domain and therefore also in each obstacle marginal, without a scale-dependent relative-error claim.

ORM's exact finite decomposition gives
\[
\mathcal I_{w,J_N}(u)=V_w(J_N)-\mathcal V_{w,J_N}(u)
-\int_0^u\mathcal H_{w,J_N}(v)\,dv.
\]
The two variance errors each cost at most \(E_N(w)\), and the endpoint integrand error at most \(2E_N(w)/\gamma\). This verifies LOR21 with \((2+2U/\gamma)E_N(w)\). The endpoints of an increment can individually be bounded at \(u_0,u_1\), giving the stated \((4+2(u_0+u_1)/\gamma)E_N(w)\) error. No pointwise response density has been passed to the limit.

After integrating LOR19 on a fixed interval, this error tends to zero. The truncated overlap increases to \(\mathcal L_e(w)\) by nonnegative summation. Consequently LOR22 holds for every \(0\le u_0<u_1<\infty\).

Subtracting the explicit continuous primitive
\[
Q_w(u)=\frac{c_\beta\kappa_k}{c_3}(1-e^{-u c_3})\mathcal L_e(w)
\]
from the continuous \(\mathcal I_w(u)\) gives a continuous nondecreasing function that vanishes at zero. Its Lebesgue–Stieltjes measure is nonnegative. Thus the comparison holds on all Borel subsets of \([0,\infty)\), including the correct zero mass at zero, and proves LOR5. LOR6 follows by integration and the nonnegative endpoint term in the exact decomposition. There is no endpoint fee to subtract from this lower retained-response contribution.

An absolutely continuous lower component does not exclude a singular continuous residual measure. The proof fixes \(w\) and a finite intensity interval, integrates the finite response, and only then takes the free-volume limit. No monotonicity or uniform integrability of \(\mathcal R_{w,J_N}(u)\) in \(N\), whole-record limit, growing-\(R\) cutoff or derivative interchange is used.

## 8. LOR23–25: the constrained three-point minimization

Write \(a_k=\gamma+q\), \(d_k=a_k-2r\), \(b_k=\gamma a_k-2r^2\), \(h_k=a_k+2\gamma-4r\), as in LOR23. Positive definiteness on the symmetric endpoint/center subspace gives \(b_k>0\); the vector \((-1/2,1,-1/2)\) gives \(h_k>0\). The two-point matrix at displacement \(e\) gives \(r<\gamma\), and \(a_k>0\).

The pair capacity is \(2/a_k\). The triple energy and the probability simplex are invariant under exchanging endpoints. Strict convexity therefore makes the unique minimizing charge symmetric, of the form \(((1-y)/2,y,(1-y)/2)\) with \(0\le y\le1\). Its exact energy is
\[
E(y)=\frac{a_k}{2}-d_k y+\frac{h_k}{2}y^2.
\]
If \(d_k\le0\), its constrained minimum is at \(y=0\). Thus adding the center has no capacity increment in this branch. If \(d_k>0\), the minimizer is \(y=d_k/h_k\), strictly between zero and one because \(h_k-d_k=2(\gamma-r)>0\). The algebraic identity
\[
a_kh_k-d_k^2=2b_k
\]
gives minimum energy \(b_k/h_k\). Subtracting the pair capacity gives
\[
\frac{h_k}{b_k}-\frac2{a_k}
=\frac{d_k^2}{a_kb_k}.
\]
This proves the positive-part formula LOR25, including the zero-center-charge boundary. It would not be correct to use the unrestricted inverse-matrix minimizer in the \(d_k<0\) branch. The generic theorem uses the actual \(\kappa_k\), which may be left zero; this review does not manufacture an additional admissible generic probe as a counterexample or infer strictness from positive definiteness alone.

## 9. LOR26–32: strictness for the actual ordinary and fractional probes

The ordinary normalization is rate one per directed nearest-neighbor jump, with symbol \(a(\xi)=2\sum_j(1-\cos\xi_j)\). The fractional probe uses each individually fixed \(p\in(1,3/2)\), \(s=(3-p)/2\in(3/4,1)\), and the full-space generator is constructed before killing. These are changes of the independent probe only.

For \(s=1\) and for every such fixed fractional \(s\), \(a(\xi)^{-s}\) is integrable on the torus: its only zero is at the origin, where \(a(\xi)\asymp|\xi|^2\), and \(2s<3\). The Fourier representation of \(k\) is therefore legitimate. Approximating this multiplier in \(L^1\) by a trigonometric polynomial makes its coefficients vanish at infinity with an error bounded by the approximation norm. This directly proves the decay used in LOR27; the sharp spatial-power or heat benchmarks are unnecessary.

For \(0<s<1\), the Gamma formula and the ordinary heat kernel give
\[
q_s(z)=\frac{s}{\Gamma(1-s)}
\int_0^\infty p_\tau(z)\tau^{-1-s}\,d\tau,\qquad z\ne0.
\]
Each rate is positive because a finite prescribed nearest-neighbor path has positive probability during any positive time interval. Summing these rates uses \(1-p_\tau(0)\le\min(1,6\tau)\); the integral is finite both near zero and at infinity for \(0<s<1\). The ordinary case has six unit rates. Hence in both cases \(\rho_s\) is positive and finite, with both perpendicular rates \(q_s(\pm e_2)>0\).

The finite total rate and the integrable multiplier justify exchanging the jump sum with the Fourier integral: the integrand's absolute sum is bounded by \(2\rho_s a(\xi)^{-s}\). The generator multiplier is \(a(\xi)^s\), so their product has inverse Fourier transform \(\delta_0\). This verifies \(Q_sk=\delta_0\), with the exact normalization and without a killed/fractional-operator interchange.

The potential \(h(x)=[k(x+e)+k(x-e)]/[\gamma+k(2e)]\) equals one at \(\{-e,e\}\), is nonnegative, bounded, and tends to zero at infinity. Away from those two sites it is harmonic for the actual finite-rate generator, so it satisfies the stated convex average.

If a value exceeds one, decay implies that a global maximum greater than one is attained away from the pair. Equality with its convex average forces every positive-rate neighbor to have that same maximum. From any point off the pair, one of the two perpendicular rays avoids the pair forever: move away from the plane \(x_2=0\), or choose \(+e_2\) when \(x_2=0\). Positive perpendicular rates propagate the maximum along that ray, contradicting decay. Thus \(h\le1\). If \(h(0)=1\), the same propagation along the ray from zero gives the same contradiction.

Therefore \(2r/a_k=h(0)<1\), and \(d_k>0\), \(\kappa_k>0\). The argument pays strictness with the actual walk generator and decay, not with positive definiteness alone. The separately constructed NCO/FOC avoidance marginals supply the probe premise at the same normalization. No uniform lower bound as a fractional parameter approaches its endpoints, new trajectory-space construction, or Ising power comparison is inferred.

## 10. LOR33–35: actual loss stays positive while the raw certificate vanishes

For \(n\ge2\), \(O_n=J_n\setminus\{-e,e\}\) contains every nearest neighbor of the two retained endpoints. Thus in the actual deleted graph \(H_n\), both endpoints and the deleted center \(0\) are isolated. The fixed-source restriction \(z_n=w\mathbf1_{O_n^c}\) can still have mass outside \(J_n\); that remainder is disconnected from the three-vertex component during the two chosen restorations.

The first edge joins a positive endpoint mass to a zero center mass, so both its direct merge and actual variance increment vanish. Its FK bit is an independent Bernoulli \(t\). Before the second edge, its two endpoints are always disconnected. Their mass product has expectation \(t w_{-e}w_e\), so the second direct term and actual increment are exactly \(2t^2w_{-e}w_e\). Equivalently, the isolated two-edge Ising path has endpoint correlation \(t^2\).

All remaining restored-edge increments for this same \(z_n\) are nonnegative. This comparison is exact in every sufficiently large free box. Taking its free-volume limit at fixed \(n,w\) is justified by bounded two-point functions and summable source, and yields LOR34. It does not require defining an infinite whole sequential certificate.

MCD4 applies to the exact \(O_n\), original full-graph free vacuum, independent fresh \(H_n\)-FK law, and masses from this same \(z_n\). With the unchanged \(w\) and \(|O_n|\to\infty\), it gives LOR35. The actual loss is bounded below by the fixed positive two-edge constant, so the ratio of this raw matching certificate to that loss tends to zero.

This is an actual cubic-lattice example. It excludes a uniform positive proportional lower comparison of this particular raw certificate with all such retained losses. It does not bound the loss from above, refute other justified finite-window or matching choices, alter a vacuum law, or refute the original field-limit question. MCD is used only in this illustration, not in the proof of the local response measure.

## 11. LOR36–37: all real Gaussian scales and the remaining smallness

For the unchanged Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), completing the square gives exactly
\[
w_R(b-e)w_R(b+e)=e^{-1/R^2}e^{-|b|^2/R^2}.
\]
The product of the three one-dimensional sums is bounded above by \(CR^3\) using the Gaussian integral. Summing over \(|n|\le\lfloor R\rfloor\) gives the matching lower bound for every real \(R\ge1\). The extra factor lies in \([e^{-1},1]\). Thus LOR36 has no integer-scale or source-cutoff condition.

The ratio \(\mathcal L_e(w_R)/V_R\) is at most one by LOR3, and \(1-e^{-u c_3}\le u c_3\). Consequently the explicit lower-bound expression satisfies
\[
0\le\ell_R(u)\le c_\beta\kappa_k u.
\]
For the fixed ordinary probe at \(\alpha/R\), or each fixed fractional probe at \(\alpha/R^p\), this expression tends to zero. The constants are fixed with the probe. No critical exponent or lower covariance amplitude is used for this upper estimate on the expression.

The upper estimate is on the displayed floor only. It is not an upper estimate on \(\mathcal I_w\), the actual loss \(1-A_w\), the full direct-edge sum, or long-distance source-cluster contributions. Hence the positive lower component at each finite scale and nonzero interval does not give ORM5's required scale-uniform positive normalized mass.

## 12. Verdict, exclusions and completion boundary

**PASS for the complete 30,767-byte / 351-LF freeze identified in Section 1.** I reconstructed every equation LOR1–LOR37 within its stated assumptions and found no mathematical R1. In particular, the shared-neighbor restoration schedule, separately normalized FK marginals, degree-six finite-energy constant, correlated hit/avoid rate, average over all current domains, fixed-source cumulative limit, Borel-measure order, constrained triple minimization, walk-specific strictness, same-source actual-lattice separation and vanishing explicit Gaussian floor all have the required proof.

The generic zero coefficient, empty/no-center/source-degenerate cases, repeated source diagonal, \(g_f=0\), and infinite-volume limit order do not create a hidden division or strictness assumption. The finite local result uses the actual original nearest-neighbor ferromagnet. The global continuous-measure statement retains the established critical zero-magnetization input exactly at ORM's recorded statement/applicability depth.

The manuscript still does not prove a fixed macroscopic retained-response mass, a native weighted-capacity amplitude, a pure-power Ising exponent, a non-Gaussian limiting field, all-real-mesh non-subsequence field convergence, every real Schwartz mixed moment, the complete scalar OS/clustering package, smooth separated correlators or full finite-image Möbius/SCT covariance. The original joint problem remains **OPEN**.

This report contributes one noncontributor LOR verdict and no new PM, ORM, NCO, FOC or MCD votes. Reading source identities or an author's records does not turn them into new full ancestral audits. I wrote only this new review file and its review handoff record; the candidate, all earlier mains/reviews, navigation, other units and remote state were not modified. The author must actually receive this entire frozen report before recording author acceptance or any separately reversible status-only update.

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[FOC]: https://github.com/TheorySwampland/ising-model/blob/c2698152aa6d648c332b891771cff280bd55b8e2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/fractional-obstacle-calibration.md
[MCD]: ../work/matching-certificate-decay.md
