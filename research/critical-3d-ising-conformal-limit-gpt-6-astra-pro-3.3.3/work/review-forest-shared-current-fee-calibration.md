# Independent review of forest shared-current fee calibration

2026-10-08 UTC. Reviewer: transport_review, Ising 3.3.3. Complete nonauthor mathematical review of PF v2, written by foundation_audit.

## 1. Verdict and binding

**PASS for PF v2's stated finite-forest identities and finite-tree asymptotics.** All PF1–PF17 displays, the full proof and conclusion, the actual source normalizations, the connected-observer prediction argument, the old cavity substitutions and the limiting constants have been checked. There is no outstanding required mathematical correction. One source-sector terminology clarification was identified during review and implemented in a separately frozen v2. All numbered displays and every other sentence are unchanged.

| Object | UTF-8 bytes / LF / CR | SHA-256 | Git blob |
|---|---:|---|---|
| PF v1, preserved | 12939 / 255 / 0 | 7b4500fbd7c3bd94c1c77d384bf9cbb2a486043f1a30d234697e9978c044d29b | 2cbd398349f31e10382fe926bbf6c5c90b94af9c |
| PF v2, reviewed | 13072 / 255 / 0 | b87a65c6c320b8602178ae52a989252d8056e294949246ecc0bb2fe6454d87f8 | d6d8126c7251c601663872f1b6f3963d10ee1783 |

The reviewed file is averaged-transport-application/single-current-positive/forest-shared-current-fee-calibration.v2.md. Both original versions, both author freezes, and the complete one-line difference are retained byte-for-byte in this review directory. The only changed literal-LF line is 181, immediately following PF13. The source files, complete reading ranges and actual execution boundary are recorded in forest-fee-review-evidence.json.

This reviewer did not author PF or contribute to its derivation before the freeze. Identifying the terminology ambiguity and independently checking the formulas are review acts. The analytic finite-L cross-check below is review evidence, not an inserted premise of the author's proof. PC v2 has a separate complete nonauthor review by new_unit_intake; reading that review and checking the PC input here do not create another PC review vote.

The verdict is finite and source-specific. It does not establish a critical-cubic capacity floor, a shared-current fee estimate in the actual three-dimensional state, or the original non-Gaussian conformal scaling limit.

## 2. Forest partition factors and the two-valued cost

PF retains the SC experiment exactly: the same nonzero nonnegative source w, variance V of the original zero-field free spin observable, ordered pair weights \(w_aw_bG_{ab}/V\), and physical roots when repeated marks cancel in parity. The physical two-current meeting, shared three-current meeting and independent four-current meeting remain the distinct quantities \(\delta,\rho,A\).

The SC laws \(\nu_2,\nu_3,\nu_4\) have common ordered disjoint-set coordinates but different component maps. In particular PF3 uses the unnormalized physical avoidance measure \(\nu_2\), of total mass \(1-\delta\):

\[
\varepsilon_C=\sum\nu_2 h,\qquad
\mathcal D_C=\sum\nu_2h^2,\qquad h=1-r^{-1}.
\]

There is no hidden division by the avoidance probability and no identification of h with a natural shared-current conditional hazard. This is precisely the scope of SC23 and its following boundary paragraph.

For an induced subforest H, empty boundary forces every current edge count to be even. The independent even-count sums give

\[
Z_H=\prod_{e\in E(H)}\cosh J.
\]

This is the vacuum current partition, not the spin partition with an additional factor \(2^{|H|}\). In the ratio
\(r=Z_GZ_U/(Z_{G\setminus B}Z_{G\setminus D})\),
each edge factor cancels except for an edge directly between B and D. B and D are connected nonempty sets on the positive avoidance support. Two distinct connecting edges together with the internal paths in B and D would form a cycle, so at most one exists.

Under the common finite coupling, therefore \(r\in\{1,\cosh J\}\) and \(h\in\{0,q\}\), where \(q=1-\operatorname{sech}J\). Pointwise \(h^2=qh\), and SC's mass relation immediately gives

\[
\mathcal D_C=q\varepsilon_C,\qquad
A-\delta=2\varepsilon_C-\mathcal D_C
       =(1+\operatorname{sech}J)\varepsilon_C,
\]

\[
\rho=\delta+\frac{A-\delta}{1+\operatorname{sech}J}.
\]

This proves PF4–PF5 on every stated forest with arbitrary nonnegative source. Uniform coupling is used to obtain one constant q; it is not silently dropped. For \(J=0\), h vanishes identically, so all three excesses vanish. For \(\delta=1\), the unnormalized avoidance measure is zero and the same equalities hold. Disconnected forests, isolated marked vertices, and repeated source marks do not introduce an exception.

## 3. The HP equality and positive prediction on connected observers

Let K be a nonempty deterministic connected set in a forest, with a fresh original spin field independent of all current geometry. Any component of its complement has at most one edge to K: two attachments, whether at the same observed vertex or different ones, would make a cycle. Components in other trees have no attachment.

Conditioning on the spins in K consequently introduces at most one field in each exterior component. Its magnitude is fixed; only its sign depends on the observed assignment. Spin reversal in that exterior component makes its partition independent of the sign. If a further exterior set B is deleted, each remaining piece still has at most that same one field, or no field. The numerator and denominator of the exact HP ratio

\[
\frac{Z_{(G\setminus K)\setminus B}(h^\eta)}
     {Z_{G\setminus K}(h^\eta)}
\]

are each independent of \(\eta\). Thus their ratio has zero variance under the actual boundary marginal, and the entire nonnegative HP remainder vanishes. The real conditional field has not been replaced by a free prior. This is an application of the already proved HP equations (10)–(14), with their normalized current partitions.

The direct pairwise proof in PF is also correct. If the u–v path meets K, the conditional covariance of the two spins vanishes and the mean product is \(G_{uv}\); the forced sourced path hits K with probability one. If the path is disjoint from K but in the same tree, its unique connector has endpoints z on the path and k in K. The broadcast law gives

\[
E[E(\sigma_u\mid\sigma_K)E(\sigma_v\mid\sigma_K)]
       =G_{uv}G_{zk}^{\,2}.
\]

For the sourced-plus-vacuum current, every connector edge has two even counts and is positive in their union with probability
\(1-\operatorname{sech}^2J_e=\tanh^2J_e\), independently along the connector. Its hitting probability is \(G_{zk}^2\). Multiplication by \(G_{uv}\) gives the same undivided mass. Distinct disconnected components, zero-coupling paths and repeated u=v are handled in this undivided convention. A zero two-point function is never used as a current normalizer.

After summing \(w_uw_v\) and dividing by the original V, this proves PF6:

\[
\mathscr P_w(K)/V=\Pr(C'\cap K\ne\varnothing).
\]

The capacity in PF7 is the original positive covariance quotient used in PC2:

\[
\operatorname{Cap}_w(K)=
\sup_{\alpha\ge0,\ \operatorname{supp}\alpha\subset K,\ \alpha\ne0}
\frac{(\alpha\cdot F)^2}{V\,\alpha^{\mathsf T}G\alpha}.
\]

Every unobserved source spin has one gate in K or lies in an independent tree. Its conditional mean is its nonnegative path correlation times the gate spin, or zero. Since w is nonnegative, \(Y=E(X_w\mid\sigma_K)\) is an admissible nonnegative linear spin combination. Orthogonal projection gives \(E(X_wY)=E(Y^2)=\mathscr P_w(K)\), so its coefficient vector attains the quotient \(\mathscr P_w(K)/V\). Every other trial is bounded by Cauchy–Schwarz against that projection. If \(Y=0\), every trial numerator is zero and the equality still holds.

Thus PF7 is the full nonlinear prediction equality, not merely a linear ansatz. It uses the original covariance G and the original V, not a covariance in the free complement. Randomizing K independently of the fresh spin field preserves the deterministic equality. Taking \(K=C\) and an independent \(C'\) gives PF8. Taking \(K=T\) gives the independent augmented hit of T, which PF correctly keeps distinct from the shared-source quantity \(\rho\).

The attribution is accurate: the connected-tree pair identity and its Q-average were already explicit in the earlier capacity memo A19–A20; the nonnegative Markov/projection argument was already TB12. PF supplies a direct reconstruction and the HP ratio explanation, not a new arbitrary-graph hard-pinning theorem.

## 4. Odd-path first entry and the physical defect

PF9 requires an actual conditional-law argument, not just containment \(S\subset T\subset C\). Fix the first physical marks. On a tree, its odd support is the unique forced source path S, or the retained singleton if the marks coincide. All first-current counts outside S are independent even counts with the same distribution as vacuum counts.

The event that the independent second sourced component reaches S depends on the first entry into that vertex set. It does not depend on first-current counts on edges wholly inside S. Replace those internal counts by independent vacuum counts, leaving all outside counts unchanged. The resulting first current has the full vacuum law, independent of the fixed source path and of the second source experiment. The probability of reaching S has not changed. Before replacement it is the physical joining event of the two sourced currents; after replacement it is the independent augmented current's hit of S.

This construction also applies to a repeated first mark, when S is a singleton and there are no internal path edges. Averaging the unchanged first pair law and then using PF6–PF7 proves

\[
\delta=E_{\rm original}\operatorname{Cap}_w(S)
      =E_{\rm original}[\mathscr P_w(S)/V].
\]

This argument relies on the unique tree parity configuration and connector. It is not asserted for cyclic graphs and does not turn the corresponding native/current events into the same event on arbitrary supports. Physical marks are retained throughout.

## 5. Direct substitution into the old cavity formulas

The old peer331 transfer manuscript was read completely. Its equations (14)–(16) concern exactly the same original source mixture and normalization:

\[
A-\delta=\frac2{V^2}\sum_e t_e^2(1-t_e^2)a_e^2b_e^2,
\]

\[
2V^2\delta
 =2\sum_i w_iF_i^3+
  2\sum_e t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).
\]

The local source term and both orientations of each edge are present. These formulas were already proved by finite tree cavity expansions, and their old forest bound \(A\le(1+t_{\max})\delta\) is not a new result of PF.

On the old b-ary tree set \(x=b^{-1}\), \(c=1-x\), \(\chi=1+cL\), \(N=b^L\), \(V=N\chi\), and \(t=b^{-1/2}\). An edge with child depth j has descendant cavity
\(a_j=b^{(L-j)/2}\). The old TB5 parent potential is
\(b^{(L-j+1)/2}(1+c(j-1))\); subtracting the child contribution \(t a_j=x\,b^{(L-j+1)/2}\) gives

\[
b_j=cj\,b^{(L-j+1)/2}.
\]

There are exactly \(b^j\) such edges. The powers and constants in PF12–PF13 can be checked without a graph enumeration:

| Old summand, summed over depth j | After division by \(N^2\) |
|---|---|
| \(2b^j t^2c\,a_j^2b_j^2\) | \(2c^3j^2x^j\) |
| \(b^j tc\,a_j^3b_j\) | \(c^2j x^j\) |
| \(b^j tc\,a_jb_j^3\) | \(c^4j^3x^j/x\) |

At every source leaf \(F_i=\chi\), so
\(\sum_iw_iF_i^3=N\chi^3\). Dividing by \(N^2\) gives \(\chi^3x^L\). Hence the exact finite formulas are

\[
\chi^2(A_L-\delta_L)=2c^3\sum_{j=1}^L j^2x^j,
\]

\[
\chi^2\delta_L
=\chi^3x^L+c^2\sum_{j=1}^L jx^j
                  +\frac{c^4}{x}\sum_{j=1}^L j^3x^j.
\]

This independently proves PF12–PF13 from the credited cavity identities. PC19's full-component coefficient is not used to infer either expression.

### 5.1 The v2 clarification

The term \(\chi^3x^L\) is the normalized local cavity source term just computed. It is not the contribution of the event that the first two physical marks agree. The latter has probability \(1/\chi\), and on that event TB13 gives singleton prediction \(\chi^2\). Its contribution to \(E[\mathscr P(S)/V]=\delta_L\) is therefore

\[
\frac1\chi\,\frac{\chi^2}{N\chi}=\frac1N=x^L,
\]

or \(\chi^2x^L\) after multiplying by \(\chi^2\).

The phrase “diagonal/source contribution” in v1 could obscure this distinction. V2 now states the local cavity term and the isolated repeated-mark term separately. The change clarifies the meaning of an already correct formula; no new proof or change of source law is involved. This review binds the clarified v2 while preserving v1 and its complete difference.

### 5.2 Exact finite-L cross-check against TB14

A further analytic consistency check uses the already proved odd-path mean in TB14, together with PF9. After multiplying that expression by \(\chi^2\), it is

\[
B_L=\chi^2x^L
 +c\sum_{k=0}^{L-1}x^k[(1+ck)^2+2x]
 -2cLx^{L+1}.
\]

Let \(F_L\) be the right side of PF13. Direct polynomial subtraction, using \(c=1-x\) and \(\chi_L=1+cL\), gives for each \(L\ge1\)

\[
F_L-F_{L-1}=B_L-B_{L-1}
             =c x^L(1+x+4cL).
\]

Both algebraic expressions have value one at \(L=0\). Thus they coincide for every L. Summing this difference also gives their common closed form

\[
\boxed{\quad
\chi^2\delta_L
 =1+5x+x^2-x^{L+1}(5+x+4cL).
\quad}
\]

This verifies the complete finite expression, rather than only agreement of an asymptotic coefficient. It is an algebraic cross-check of the two credited finite formulas, not a numerical fit, a symbolic-computation claim or a new premise of PF.

## 6. Limits, the PC input and the fee ratios

Since \(0<x\le1/2\), the polynomial factor in \(\chi^3x^L\) is dominated by exponential decay. The three displayed geometric moment sums in PF are correct. Substitution gives

\[
K_S=\lim\chi^2\delta_L=1+5x+x^2,\qquad
\Delta=\lim\chi^2(A_L-\delta_L)=2x(1+x),
\]

\[
K_C=\lim\chi^2A_L=K_S+\Delta=1+7x+3x^2.
\]

The first agrees with the old TB15 coefficient. The last is an independent old-cavity verification of PC19 and is not circular with PC's weighted-occupation calculation.

For the sole intermediate T coefficient, PC v2 was read in full as a PF dependency. Its connected-subtree projection identity, exact original MRCA-depth probabilities \(c/\chi\), repeated-pair probability \(1/\chi\), and summable mean bounds were checked. Writing \(q=1-\sqrt c\) and
\(A_0=1+cq/(1-q)=x+\sqrt c\), its convergent sums give

\[
K_T=A_0^2+xA_0+4x+x^2
    =1+3x+3x^2+3x\sqrt{1-x}.
\]

For clarity, this check uses the actual one-current even-padding probability q; the full augmented padding is \(t^2=x\). It does not use leaf-mass comparison as a surrogate for covariance capacity. In PC's full augmented boundary \(bq=1\), its geometric bound is correctly replaced by a summable polynomial times \(b^{-k}\); that manuscript is not assuming the stricter \(bq<1\) at this boundary.

PC v2's separate complete review was subsequently read in full. It passes that exact version after correcting v1's claim about unnormalized prediction: the vanishing quantity is \(E[\mathscr P(T)/V]\), whereas the unnormalized mean grows like \(K_T b^L/\chi\). PF consistently uses normalized capacity/prediction and does not reproduce that old wording error. No PC checker was rerun by this reviewer.

Combining the above constants with PF5 verifies every row of PF's limit table:

| Quantity, multiplied by \(\chi^2\) | Limit |
|---|---|
| \(\delta_L=E\operatorname{Cap}_w(S)\) | \(K_S\) |
| \(E\operatorname{Cap}_w(T)\) | \(K_T\) |
| \(A_L=E\operatorname{Cap}_w(C)\) | \(K_C\) |
| \(\varepsilon_{C,L}\) | \(\Delta/(1+\sqrt c)\) |
| \(\mathcal D_{C,L}\) | \((1-\sqrt c)\Delta/(1+\sqrt c)\) |
| \(\rho_L\) | \(K_S+\Delta/(1+\sqrt c)\) |

For \(b=2\), \(K_S=15/4\), \(K_T=(13+3\sqrt2)/4\), \(K_C=21/4\), and \(\Delta=3/2\). The constants are strictly positive, so ratios of these sequences are legitimate. They give exactly

\[
\frac{A_L}{\delta_L}\longrightarrow\frac75,\qquad
\frac{E\operatorname{Cap}_w(T)}
     {E\operatorname{Cap}_w(C)}
 \longrightarrow\frac{13+3\sqrt2}{21},
\]

\[
\frac{\varepsilon_{C,L}}{\delta_L}
 \longrightarrow\frac{4-2\sqrt2}{5},\qquad
\frac{\mathcal D_{C,L}}{\delta_L}
 \longrightarrow\frac{6-4\sqrt2}{5}.
\]

The square remainder is genuinely of the same \(\chi^{-2}\) order in this example and is not discarded. All means in this ratio comparison use their stated original laws. Neither \(E\operatorname{Cap}_w(T)\) nor its independent augmented hit is relabeled as \(\rho\).

## 7. Source scope and actual execution

The complete source identities, SHA-256 values, bytes, CR/LF counts, original paths and retained copies are in forest-fee-review-evidence.json. The salient adopted objects and semantic ranges are:

| Input | Exact Git blob | Reading for this review |
|---|---|---|
| SC published canonical | f5c8ac9e0049df5933a22a5f29b71f324e213ddf | Full 362 LF freshly read; original avoidance measures, cost identities and common-coordinate hazard boundary checked. Earlier SC review and exact canonical typography binding are retained, not rerun. |
| peer331 source-averaged-current-transfer | edbc0fe9b40466c788cbda2c66021c358ae8aa7a | Full 217 LF freshly read; (14)–(18), the analytic cavity expansion, source averaging and repeated marks checked. |
| NT | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | Full 255 LF freshly read; original tree/source provenance and NT18–NT20 limitations retained. No new audit of its external primary paper. |
| TB | 8a52acf6efb56a6af44759c9657bb9befb4802f7 | Full 220 LF freshly read; TB5–6 and TB12–15 reconstructed, including the finite source mixture and complete prediction. |
| PC v2 | 9a643e31e96cb9f5e1ea64836bf22223a6c0f35b | Full 345 LF freshly read; the intermediate T coefficient checked as a PF dependency. |
| PC independent review | 2e4a8bc42c375a84ca5afc6816702590eb0ccc43 | Full 265 LF freshly read after final pins were supplied; its normalization correction and exact v2 PASS status verified. |
| HP, current-hit-prediction | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Fresh lines 1–242, including all finite definitions and the actual-boundary partition-ratio remainder. Earlier complete 474 LF reading is retained, not described as another fresh full read. |
| Earlier capacity route memo | 175f70f29ccc11d021430576a5a66307a9259903 | Fresh lines 203–224 only, including A19–A20 and their proof. Whole-body retention and hashing are not claimed as whole-body semantic reading. |

The source-commit bindings stated in PF are retained as identified source provenance: SC at 84be39b1ff138f463055724155c0ae7b0e2f6a8a; the transfer note at 544dd1b0ef02e31d46094f32e09abb2e2819636d; NT/TB at b8490728fd7e6368fde0f9ba0a750b19ee18b92c. This PF review independently verifies the actual local bodies against their exact hashes/blobs. It does not claim a new remote commit/tree-membership query or a repository-wide novelty search.

The actual mathematical work here is analytic: forest partition cancellation, conditional spin laws, the parity first-entry argument, cavity substitutions, the finite-L telescoping comparison, and convergent series/ratio evaluation. **No new numerical or symbolic test program, graph scan, current-count cutoff, simulation or fitted asymptotic was used.** No author helper or PC checker was executed. The earlier memo's finite screen and the separate PC reviewer's exact calculations are not this reviewer's executions and do not replace the proofs above.

File reads, SHA/Git-blob recomputation, exact copy comparisons and one-line diff verification are recorded as identity checks, not mathematical tests. No author-frozen object, existing unit, peer file, repository ref or external message was modified by this review.

## 8. Final scope judgment

PF5 is an exact uniform-forest specialization of SC's common-set cost identities. PF6–PF9 use the genuine tree conditional law and retained original marks; the relevant HP and Markov/projection antecedents are credited. PF12–PF15 follow directly from the older cavity formulas, with the local source term distinct from the isolated repeated-mark sector. The intermediate positive-component coefficient is the correctly normalized PC v2 input, with its separate independent review retained.

The tree family has exponential volume growth, leaf-only sources and the fixed coupling \(\tanh J=b^{-1/2}\). Its complete covariance capacities have vanishing original-law means even while their ratio stays positive. It supplies neither a counterexample nor a payment for the actual critical cubic/full-Gaussian-source estimates. In particular no native/stopped capacity floor, no critical shared-current fee bound, and no non-Gaussian conformal scaling limit follow from this finite calibration.

The clarified frozen PF v2 is accepted in precisely that scope. The single terminology correction is resolved, the original v1 remains preserved, and no further correction is required.
