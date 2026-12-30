# Independent review of the plane-clearing bridge

Date: 2026-10-07, batch 9. Reviewer: augmentation_bridge, not the author of [plane-clearing-bridge.md](plane-clearing-bridge.md).

**Verdict: passed in its stated finite-graph and ordered critical-limit scope.** The reviewer read the complete manuscript, PB1–PB44, and independently reconstructed the accepted vacuum/source exchange, actual deletion martingale, fixed-original-denominator loss budget, packing constant, full-Gaussian plane application and actual quartic clearing identity. No mathematical correction is required. The exact finite checker was read completely and rerun without changing its stored result.

| Frozen main-file identity | Value |
| --- | --- |
| SHA256 | 7bc22339fabef491beca914c14717e6e1ca20f73983c24f3fadf935aff38a6ed |
| Git blob | 4b94481e9b8049605e01e3c6cf7e88ce84dfe9f4 |
| Bytes / lines | 28,288 / 451 |
| Status at this snapshot | Complete proof; independent non-author review pending |

The author and reviewer exchanged intermediate identities and review status. This is a separate proof reconstruction, not blind external refereeing. The reviewer is the author of augmentation-transfer.md; the present identities were checked directly from their component sums rather than accepted because of that cross-reference.

## 1. Sources actually read and the boundary of the audit

All seven peer files below were read in full through the GitHub plugin at the single fixed main commit 52d694c8b02206c991d8d7483f129b8eeddcbb41. Their blob identities were separately checked. Other units were read only.

| Complete file | Blob |
| --- | --- |
| [plane-vacuum-clearing.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md) | 95701e60d411ed64ac482d9213d94ff70e9ca154 |
| [plane-vacuum-clearing-review.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) | 5f6f2580e8dde75f882b05ea65cf7d6cfb42ddd4 |
| [annealed-defect-deletion.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md) | be85bd3cfddb178eba4159f32a548f4b1445fdb7 |
| [annealed-defect-deletion-review.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion-review.md) | 4b1a7175b4631cc3519b14e82946784131df4d05 |
| [visited-deletion-loss.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md) | 5643076271f091a8193151ca2ae1a05f827703af |
| [visited-deletion-loss-review.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss-review.md) | 960e68a101120ee0bda96261af24d00cc0a3dbf6 |
| [current-hit-prediction.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da |

For current-hit-prediction, the complete main proof, including its verification and ordered-exhaustion sections, was read. No separately named review of that note is claimed as a new read here. Its singleton identity (18) and complete-component clearing representation (15b) were also checked directly in the new contractions below.

The selected-scale first and second contact moments, uniformity over opposite-block endpoints, and almost sure finiteness needed to interpret actual critical current components are adopted from the fully read plane main and review. This audit checks their exact stated hypotheses and their use in PB26–PB36 and PB44. It does not claim to have freshly reconstructed the entire upstream SQ proof or the primary critical-current finiteness theorem. Those inputs have the provenance explicitly recorded in the peer main and review; the new finite identities do not depend on an asymptotic contact hypothesis.

The local source definitions in even-port-transfer §2 and the source-star proof in scale-transfer §3 were read back for PB37–PB38. The variance tiling needed for PB29 and PB33 was independently reconstructed below. The visited-deletion files were checked to ensure that one-vertex occupation or conditioned loss was not silently promoted to a comparison of whole component laws.

A later main refresh to 240b360649f468716071ad53cf954038372e038c was reported during this audit. This review remains an audit against the fixed 52d sources listed above. It does not claim a full read of the later peer revisions; the author is recording that separate directional readback.

## 2. PB3–PB11: the finite activities and the accepted exchange

All currents retain their full nonnegative integer multiplicities. The activity \(b_w(K)\) contains ordered source labels, including repetitions, and requires every vertex of \(K\) to belong to the connected marked component. A singleton is connected. The source coefficients are the same fixed coefficients restricted to each induced remainder.

For a specified complete component \(K\), every crossing edge has zero count in both currents. The exterior thus contributes exactly \(W_{A\setminus K}=Z_{A\setminus K}^2\). Dividing by the original source partition sum \(V_AW_A\) gives PB5. Summing all possible complete marked components gives the total mass one. The formula also shows that a component of positive \(Q_{w,A}\)-mass contains a site with positive source coefficient.

For two successive components, multiply PB5 by the acceptance factor \(V_{A\setminus K}/V_A\) and by the next \(Q\) probability. The middle variance and partition factors cancel:
\[
 \nu_A(K,L)=
 \mathbf1_{\{K\cap L=\varnothing\}}
 \frac{b_w(K)b_w(L)W_{A\setminus(K\cup L)}}{V_A^2W_A}.
\]
This is symmetric before normalization. Its mass is \(E_Q(V_{A\setminus K}/V_A)=1-\delta_A\). It is not the unweighted two-step \(Q\) law. If the source is extinct, its accepted continuation contributes zero; no zero-variance normalized law is needed.

For PB7, fix a complete vacuum-cleared record \(r\), including its internal two-current values, with union \(S\). Its raw weight is \(a(r)\), and its probability on \(A\) is
\[
 a(r)\frac{W_{A\setminus S}}{W_A}.
\]
If \(D=A\setminus S\), multiplication by \(V_D/V_A\) and by \(Q_{w,D}(K)\) leaves
\[
 \frac{a(r)b_w(K)W_{A\setminus(S\cup K)}}{V_AW_A}.
\]
In the reverse order, first taking \(K\) from \(Q_{w,A}\), requiring it to avoid the fixed marks \(B\), and then clearing \(B\) by vacuum currents on \(A\setminus K\), gives exactly the same weight. All marked vacuum components remain complete in either order because their crossing currents are zero. The equality therefore holds for every bounded test of both records, including retained source labels and internal records.

This proves the full accepted exchange, not only equality of one scalar expectation. Summing with test one gives
\[
 E_{\rm vac}V_{D_B}=V_A\,Q_{w,A}(K\cap B=\varnothing),
\]
with the original \(V_A\). No fresh choice of source or unweighted identification of the two procedures is made.

Set \(X=V_{D_B}/V_A\), \(q=EX\), \(p=1-q\). The law of the cleared record produced after conditioning the first source component to avoid \(B\) has density \(X/q\) with respect to the original vacuum-cleared law when \(q>0\). Consequently
\[
 E_{\widehat P_B}(1-X)
 =1-\frac{EX^2}{q}
 =p-\frac{\operatorname{Var}X}{q},
 \qquad
 \chi^2(\widehat P_B\Vert P_B)=\frac{\operatorname{Var}X}{q^2}.
\]
The total variation is \(E|X-q|/(2q)\). Since \(0\le X\le1\),
\(E|X-q|=2E(X-q)_+\le2q(1-q)\), proving the bound by \(p\). The \(q=0\) case correctly stays with the unnormalized exchange. These calculations justify every normalization and direction in PB9–PB11.

## 3. PB12–PB18: the actual full-lifetime martingale

The test \(g(K)\) is fixed as a function of the component, with \(0\le g\le1\). It may remember an original scale, plane or independently sampled marks. It is not recalibrated from the current remainder. Its transform is
\[
 F_g(A)=V_AE_{Q_{w,A}}g(K).
\]
Using the symmetric \(\nu_A\),
\[
 \frac{E_QF_g(A\setminus K)}{V_A}
 =\int \nu_A(dK,dL)g(L)
 =E_Q\!\left[\frac{V_{A\setminus K}}{V_A}g(K)\right].
\]
Multiplying by \(V_A\) proves PB14. GKS gives nonnegativity of its right-hand side. No deterministic monotonicity of \(F_g(A)\) is being assumed.

The actual history uses the unweighted \(Q_{w,A_j}\) transition at every step. With the original \(V_0\) frozen,
\[
 v_j=\frac{V_j}{V_0},\qquad
 J_j=v_j-v_{j+1},\qquad
 f_j=\frac{F_g(A_j)}{V_0},
\]
PB14 gives
\[
 E[f_{j+1}\mid\mathcal F_j]
 =f_j-E[J_jg(K_j)\mid\mathcal F_j].
\]
Thus \(Z_m=f_m+\sum_{j<m}J_jg(K_j)\) is a martingale. The stated bound is pathwise:
\[
 0\le Z_m\le v_m+\sum_{j<m}J_j=1.
\]
In a finite graph, each non-cemetery deletion removes a positive-source site, so extinction occurs after at most the number of positive-source sites. The conventions after extinction make \(f_j=J_j=g(K_j)=0\) there. Consequently the terminal identity
\[
 E\sum_{j<\tau}J_jg(K_j)=p_g
\]
is a bounded finite-horizon consequence. It does not require an integrability assumption for an unbounded stopping time.

Independent marks may be sampled once and then conditioned on: the actual deletion transition is independent of their values. Alternatively their component hit probabilities can be averaged into the fixed \(g_p(K)\). Both constructions give PB17. Since the terminal capture \(Y_g\) is in \([0,1]\), the elementary estimate
\[
 EY_g\le\varepsilon+(1-\varepsilon)P(Y_g\ge\varepsilon)
\]
gives PB18, including its positive part. A positive value of this whole-lifetime capture does not force a macroscopic single deletion.

## 4. PB19–PB25: the original-denominator budget and the constant \(1/4\)

For the actual induced remainder, the inherited quartic activity expansion and its accepted exchange give
\[
 E[D_{j+1}\mid\mathcal F_j]\le D_j.
\]
Its proof inserts \(V_{A_j\setminus T}/V_{A_j}\le1\) into the nonnegative quartic component sum. This is annealed quartic monotonicity. It makes no assertion that \(D_{A\setminus K}\le D_A\) for each realized \(K\).

Put \(\Delta_j=V_j-V_{j+1}\). The one-deletion identity gives
\(E[\Delta_j\mid\mathcal F_j]=D_j/(2V_j)\) before extinction. Therefore
\[
 E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_j-E[\Delta_j^2\mid\mathcal F_j]\le D_j.
\]
Extinction contributes zero. Summation and \(ED_j\le D_0\) yield
\[
 E(1-v_m)\le E(1-v_m^2)
 \le\min\{1,mD_0/V_0^2\}
 =\min\{1,2m\delta_0\}.
\]
The normalization is the original \(V_0^2\) at every step. No inverse of a small surviving variance occurs, and the estimate is not an estimate for \(E\delta_j\).

The bounded martingale gives
\(Ef_j\ge p_g-E(1-v_j)\ge p_g-2j\delta_0\).
On a surviving state,
\(E[g(K_j)\mid\mathcal F_j]=f_j/v_j\ge f_j\).
The cemetery case has both sides zero. Hence
\[
 E g(K_j)\ge(p_g-2j\delta_0)_+.
\]
For disjoint components the capacity assumption bounds the sum of their \(g\) values by \(k\). Taking expectations and summing the displayed positive parts gives
\[
 k\ge\sum_{j\ge0}(p_g-2j\delta_0)_+
 \ge\int_0^\infty(p_g-2t\delta_0)_+\,dt
 =\frac{p_g^2}{4\delta_0}.
\]
This proves the constant \(1/4\). The zero cases are consistent: if \(k=0\), then \(p_g=0\); if \(\delta_0=0\), a positive \(p_g\) would contradict the finite packing budget.

For fixed marks \(B\), the bound \(k=|B|\) holds pathwise. For independent marks with fixed probabilities \(p_z\),
\[
 g_p(K)\le\sum_{z\in K}p_z,\qquad
 \sum_i g_p(K_i)\le\sum_zp_z.
\]
The latter deterministic capacity can be fractional. It is valid because the removed components are disjoint, not because an annealed mark count is an integer. More general independently chosen finite mark sets admit the corresponding mean-count bound.

## 5. PB26–PB36: the selected plane and the same full Gaussian source

The imported contact theorem applies uniformly to endpoints in the two opposite macroscopic blocks at the selected scales. Its quantitative input is
\[
 \chi_R\asymp(R+1)^3h_R,\qquad
 h_R\ge c(R+1)^{-3/2},
\]
together with a positive lower quantile for
\(a_R|K\cap\Pi_R|\), where \(a_R=(R+1)/\chi_R\).
It follows that the independent mark test
\[
 g_{R,\lambda}(K)=1-e^{-\lambda a_R|K\cap\Pi_R|}
\]
has expectation at least \(c_f(1-e^{-b\lambda})\) for the peer's two-block source. Its disjoint-component capacity is
\(|\Pi_R|(1-e^{-\lambda a_R})\). These parameters remain fixed when taking remainders.

The full Gaussian application keeps
\(w_R(x)=e^{-|x|^2/(2R^2)}\) at every site and uses its full \(V_R,F_R,Q_{w_R}\) and fourth cumulant. The Gaussian is bounded below on both macroscopic blocks; for example the stated blocks have \(|x|^2\le18R^2\), so \(w_R(x)\ge e^{-9}\). Selected-scale cross correlations and the original variance bound therefore give
\[
 Q_{w_R}\{a\in A_R^+,b\in A_R^-\}
 \ge \frac{cR^6h_R}{CR^3\chi_R}\ge c'>0.
\]
The endpoint contact estimate is uniform on these pairs, whose roots move with \(R\). Restricting the nonnegative full source-pair sum proves PB28 for that same full Gaussian law. It does not replace the source by its restriction to the two blocks or alter a denominator.

The Gaussian variance comparison can be obtained directly. A positive Gaussian plateau on a scale-\(R\) cube gives \(V_R\ge cR^3\chi_R\). For the upper bound, tile by cubes of side comparable to \(R\); each unweighted cube sum has standard deviation at most \(CR^{3/2}\chi_R^{1/2}\), and the sum of Gaussian coefficient suprema over the rescaled tiles is bounded. The \(L^2\) triangle inequality gives \(V_R\le CR^3\chi_R\).

The one-visit identity from current-hit (18), contracted with the unchanged source, is
\[
 Q_{w_R}(z\in K)=F_R(z)^2/V_R.
\]
It includes repeated source marks and gives PB32 exactly. For the two-block source, the stated leg bounds and opposite-block covariance yield the contact first moment \(O(R^2h_R)=O(a_R^{-1})\).

For the Gaussian, the cube-overlap comparison
\(\Gamma_s^2\asymp s^3\chi_s\) does not need a correlation exponent. One obtains its lower direction by a larger cube's overlap weights and then covers that cube by finitely many smaller translates. Covering a scale-\(LR\) cube by \(O(L^3)\) scale-\(R\) translates and using the \(L^2\) triangle inequality yields
\(\chi_{LR}\le CL^3\chi_R\).
For \(|z|_\infty\le R\),
\[
 |x|^2\ge\tfrac12|x-z|^2-|z|^2
 \quad\Longrightarrow\quad
 w_R(x)\le e^{3/2}e^{-|x-z|^2/(4R^2)}.
\]
A dyadic-shell sum with the preceding susceptibility bound converges, proving \(F_R(z)\le C\chi_R\). Thus the same contact first moment is \(O(a_R^{-1})\), and \(1-e^{-u}\le u\) gives
\(p_{R,\lambda}\le\min\{1,C_w\lambda\}\).
All translation and susceptibility comparisons here concern the original infinite state, not a randomly punctured graph.

Since \(a_R\to0\) on the selected scales, each fixed \(\lambda>0\) has
\[
 C_R(\lambda)
 =\frac{p_{R,\lambda}^2}{4|\Pi_R|(1-e^{-\lambda a_R})}
 \asymp_{w,\lambda}\frac{\chi_R}{R^3}.
\]
The lower constant uses the actual contact quantile; the upper one already follows from \(p\le1\). The selected lower bound is of order at least \(R^{-3/2}\), which still vanishes.

For the optimization over all strengths, eventually \(a_R\le1\). Combining
\[
 1-e^{-a_R\lambda}\ge(1-e^{-1})\min\{a_R\lambda,1\},
 \qquad p_{R,\lambda}\le\min\{1,C_w\lambda\}
\]
on the three intervals \(0<\lambda\le1\), \(1\le\lambda\le a_R^{-1}\), and \(\lambda\ge a_R^{-1}\) gives respectively
\[
 C_R(\lambda)\le
 \frac{C\lambda}{a_RR^2},\qquad
 \frac{C}{a_R\lambda R^2},\qquad
 \frac{C}{R^2}.
\]
Their common bound is \(C\chi_R/R^3\). The actual infrared susceptibility upper bound then makes this at most \(C'/R\).

The direction of the conclusion is correct and important: PB36 bounds the optimized right-hand side of the lower certificate \(\delta_R\ge C_R(\lambda)\). It does not bound \(\delta_R\) from above. It excludes a scale-uniform success of this particular mark-counting certificate, even if the strength depends on \(R\). It does not exclude a positive actual fourth amplitude or a different geometric capacity estimate.

## 6. PB37–PB40: comparison and calibration

The original-source identity
\(\delta=\sum_{x,y}\nu(x)\nu(y)R_{xy}\), with
\(\nu(x)=w_xF_x/V\), agrees exactly with even-port §2.6. The source-star inequality in scale-transfer §3 gives
\[
 R_{xy}\ge G_{xy}\max\{F_x/F_y,F_y/F_x\}\ge G_{xy}
\]
where the denominators are positive. It comes from a sourced-component complement identity, GKS and the exact singleton visit formula. It is not an assumed comparison between two augmented components and the physical two-current joining event.

The opposite source blocks have positive \(\nu\)-mass by the stated lower bounds on \(F\) and upper bound on the original \(V\). Restricting the nonnegative sum to those blocks proves PB38. The note correctly claims no improvement over this older order of lower bound. As a consistency check, the same earlier scalar seed
\(\delta\ge V/(\sum_xw_x)^2\), together with the full Gaussian variance comparison and \(\sum_xw_R(x)\asymp R^3\), already gives the Gaussian bound \(c\chi_R/R^3\) at all scales. PB38 is consistent with that stronger scope of the inherited scalar estimate.

For \(n\) independent fair spins and the flat source, direct moments give \(V=n\) and \(-\kappa_4(M)=2n\). Every source deletion is a uniformly selected singleton and each original-normalized jump is \(1/n\). Fixed independently sampled marks give \(Y_B=|B|/n\); averaging them into the test gives \(Y_g=r\) identically. Thus the asserted positive lifetime capture can coexist with \(\delta=1/n\to0\). The manuscript correctly presents this as a finite Ising calibration, not a counterexample to the specified interacting critical cubic model.

## 7. PB41–PB44: the actual quartic law and the limit order

In PB41, the quartic activity comes from two currents whose boundaries are the two original source pairs. The four labels are ordered and retained under parity cancellations. On the joining event their full union component contains all four formal labels, including all coincident-label cases. The exterior is two sourceless currents. Thus
\[
 D_A=\frac2{W_A}\sum_T b_{4,w}(T)W_{A\setminus T}.
\]
The factor two is the standard marked four-point switching factor. Equivalently, draw two independent original source pairs with weights \(w_aw_bG_{ab}/V_A\), draw their two sourced currents, and condition the two roots to be connected in the union of those currents. The conditioning probability is \(\delta_A\), and the resulting full-component law is exactly \(\mathcal R_{w,A}\). No extra vacuum current is attached to either original sourced current in this definition.

Fix a vacuum-cleared complete record \(r\) with union \(S\). Multiplying its probability \(a(r)W_{A\setminus S}/W_A\) by the quartic expansion in the remainder cancels that remainder partition factor. The remaining raw contribution is
\[
 \frac2{W_A}\,
 a(r)b_{4,w}(T)W_{A\setminus(S\cup T)}
\]
for \(T\cap S=\varnothing\). Summing the cleared records first is possible exactly when \(T\cap B=\varnothing\), and gives \(W_{A\setminus T}\). This proves
\[
 E_{\rm vac}D_{D_B}
 =D_A\,\mathcal R_{w,A}(T\cap B=\varnothing).
\]
If \(D_A=0\), the nonnegative activities all vanish and the unnormalized identity still holds. Independent marks simply average the avoidance indicator into its product probability.

Dividing the same identity by \(2V_A^2\) gives
\[
 E_{\rm vac}\!\left[
    \left(\frac{V_{D_B}}{V_A}\right)^2\delta_{D_B}\right]
 =\delta_A\,\mathcal R_{w,A}(T\cap B=\varnothing).
\]
This is PB43, with \(\delta_{D_B}=0\) at source extinction. Removing the squared variance acceptance would be unjustified. The sourced-pair-plus-vacuum plane contact quantile has not been identified with a quantile under \(\mathcal R_{w,A}\), and the manuscript explicitly leaves that quartic comparison open. One-vertex occupation bounds in visited-deletion-loss do not provide it.

For the critical passage, the order is fixed source scale \(R\), fixed \(\lambda\), fixed finite plane and marks, then free outer-box exhaustion. A compact source is held fixed before that exhaustion. For the full Gaussian, restricting the same \(\ell^1\) source to the outer boxes gives convergence of its fixed-order spin moments by deterministic coefficient tails and local spin convergence. There is no scale-dependent replacement of its coefficients.

To identify the finite-plane actual current hitting quantity, the peer's local current convergence and finiteness of the relevant fixed-endpoint components provide finite complete-record certificates. A missed finite plane is certified by the zero crossing edges of a finite component; a hit is certified by a finite path. The fixed endpoint truncation is removed only after this argument. Gaussian \(\ell^1\) tails and \(G\le1\) then allow the full source-pair sum; finitely many random mark configurations are averaged afterward. No uniform finite observation window for growing \(R\) is asserted.

Every finite outer box has its own bounded lifetime capture \(Y_{R,H}\). The equalities of its expectation with \(p_{R,\lambda,H}\), and the bounded-variable probability inequality, pass to PB44 once this static quantity converges. No common limiting deletion history or infinite-Gaussian stopping time is constructed or needed. The lower deficit certificate separately passes through convergence of the original second and fourth spin moments. Only after these fixed-\(R\) statements are obtained are the selected scales sent to infinity.

## 8. Exact checker audit and remaining scope

The complete [checker](../check/plane-clearing-bridge-check.py) was read before execution. Its source SHA256 was bee40778d534514e2d52ec9535b2fd274a7919b9ff50641eebb4f8d91d863f9b. It uses rational spin enumeration for \(V,D,G\), independently of the current support enumeration.

On a forest, a parity assignment fixes the sourced path. On every other edge the two currents are both even and their union is positive with exact probability \(\tanh^2J\). On a forced path edge the union is certainly positive. For the quartic experiment the union of the two source paths is forced, with all other edges again governed by the exact even/even law. These facts justify the finite support sums for all integer current multiplicities; the checker imposes no multiplicity cutoff.

The checks retain unequal source coefficients, a zero coefficient in the star fixture, repeated formal endpoints, disconnected induced remainders and source extinction. The joint records in PB7 compare both the source component and the entire removed set; they do not only compare their total masses. The recursive lifetime calculation verifies the terminal capture, and the separately generated two-sourced-current quartic law verifies its mass \(\delta\) before checking PB42.

The script writes a result beside its own path and has no built-in no-write option. To preserve the author's result, the reviewer copied the unchanged script to a fresh scratch directory and ran that copy with uv run --no-project python. Its generated JSON was byte-identical to the existing [result](../check/plane-clearing-bridge-check.json), and the repository result was checked unchanged before and after the run. Its SHA256 is 0b08a5d1438278469619115568394668d8a577eecb722852510d36513b59b5c8.

| Exact fixture | Nonzero-source induced states | Joint source/cleared records | Quartic component records |
| --- | ---: | ---: | ---: |
| Unequal path | 7 | 28 | 17 |
| Unequal star | 14 | 83 | 43 |
| Total | 21 | 111 | 60 |

All checks passed. Their scope is finite normalization and algebra; they supply no critical asymptotic estimate. No additional test fixture, Monte Carlo sample or fitted exponent was introduced in this audit.

The retained conclusions are the exact accepted exchange, the actual full-lifetime bounded martingale, the original-denominator packing certificate, its precise optimized mark-count limitation, and the quartic clearing identity for the correct physical law. A scale-uniform lower fourth amplitude still needs an additional estimate on the actual deletion horizon, a macroscopic jump, a stronger relevant capacity, or the original two-current joining interaction. Pure-power normalization, uniqueness of the scaling limit and full conformal covariance remain outside these results.
