# Independent review of the component-information transfer

Batch 11. Reviewer: ghost_geometry11, a non-author of the reviewed manuscript and checker. **Verdict: PASS at the stated finite-graph and conditional-limit scope.** No correction to the frozen manuscript was required by this review. The prescribed three-dimensional non-Gaussian conformal limit remains open.

## 1. Frozen objects and exact reading scope

This review binds the following complete files, not a title, an earlier revision, or an abstract.

| Object | Bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [component-entropy-transfer.md](component-entropy-transfer.md) | 27432 / 406 | e5ea7cb82c4becde607a3ce418c98ce8dfca9c2ada7f9833d92a6e2666b71a7b | d6e18f71d8f876c436f6f7560737230f53ac0b4f |
| [component_entropy_transfer.py](../check/component_entropy_transfer.py) | 11356 / 267 | 0af5d3543dc5ab6d07c8e12a279b4ca864e6b83e38da231a8bbe1a2c66bed25a | 69c947d311efabae78ba19a68411ce09ec0e5211 |
| [component-entropy-transfer-result.json](../check/component-entropy-transfer-result.json) | 7509 / 283 | a88b845ec0a689142d552c8bbb966bcc2753a6332562dba9b56f4215610a57fb | 2616b276aed9cd971e239f43cf4ae341eda1d755 |

I read all 406 manuscript lines and all 267 checker lines, independently reconstructed CE1–CE33, and reran the checker from a separate scratch directory. Its output is byte-identical to the frozen result. The three original files retained the hashes above.

The common repository checkpoint is [047b2744f581ba861fe41424c559588792a20d72](https://github.com/TheorySwampland/ising-model/tree/047b2744f581ba861fe41424c559588792a20d72), tree bc88bef97e666436be5d298f290f406115721d8a. I independently matched all ten peer scratch files in the author's batch-11 source record to the complete pinned tree, their byte counts, SHA-256 values and Git blobs. Identity verification is not a claim that I newly read or certified all ten full manuscripts.

The mathematical review uses the already reviewed own AT/GI finite-current identities, with the required history algebra reconstructed below. For peer provenance I separately read unit 3.3.5 [positive-response-transfer.md, §3](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/positive-response-transfer.md), lines 100–201, covering PR10–PR20. This confirms the manuscript's attribution of the exact two-step TV statements and conditional-disjoint entropy identity. In particular PR's unnormalized \(J\) must be divided by its accepted mass before comparison with CE's normalized \(J_m\).

For the only actual critical spatial input in the calibration, I separately read unit 3.3.1 [horizon-entropy-clearing-criterion.md, §§3.1–3.2](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/horizon-entropy-clearing-criterion.md), lines 145–222, including HE10 and HE13, and checked the stated translation/Cauchy–Schwarz alternative in own SO12–SO13. HE's blob is fdd4af53822352f0f48a36c21ba772cb2671ea10; PR's is bcdc72a3b4762271836c7ef14b58d8e946608803. The upstream selector, infinite-volume critical-state theory, all-space induced-path theorem, and unrelated Gaussian heat/IIC chains were not newly audited in this review. CE states that boundary correctly and does not use those unrelated chains to prove its finite information formulas.

The raw audit receipt is retained in scratch as batch11_ce_independent_audit.json; the author's full source inventory is batch11_entropy_sources.json. The receipt records one harmless harness correction: the checker prints JSON to stdout, whereas my first wrapper expected it to create a result file. The checker itself exited zero on that attempt. The corrected wrapper captured stdout; neither checker source nor manuscript was changed.

## 2. Complete histories: support, normalization and TV

All identities here hold for an arbitrary finite free zero-field ferromagnetic graph, finite nonnegative couplings, and a fixed nonnegative nonzero source, including zero-weight sites. They do not use dimension, regularity of a spatial source, or a critical temperature.

Let \(D_i\) be the actual remaining domain after \(i\) complete sourced-plus-vacuum components, including the original ordered endpoint marks. Multiplying the actual transition probabilities shows that the variance normalizers telescope only after multiplication by
\[
A_m=\prod_{i=1}^{m-1}\frac{V_{D_i}}{V}.
\]
The final factor \(V_{D_m}/V\) must not appear. The source normalizer for the last sampled component has already been paid before that last transition. Summing all internal current multiplicities leaves the squared exterior partition function; it does not remove its interaction with other complete components.

Consequently, with \(\mu_m=Q_H^{\otimes m}\) and \(\mathcal D_m\) the pairwise-disjoint proper-record event,
\[
\Sigma_m=A_m\mathsf P_m
=\mathbf1_{\mathcal D_m}W_m^2\mu_m,\qquad
0\le A_m\le1,\quad W_m\ge1.
\tag{RCE1}
\]
Every disjoint record having positive independent weight has positive remaining variance at every required transition. Thus its actual density is \(W_m^2/A_m\ge1\). Actual proper histories cannot overlap. Their only additional support consists of cemetery records, which have independent probability zero.

It follows by the positive/negative part of the difference measure, without a coupling estimate, that
\[
\|\mathsf P_m-\mu_m\|_{\rm TV}
=\mu_m(\mathcal D_m^c)=h_m.
\]
For \(T_m>0\), the normalized accepted density is \(W_m^2/T_m\ge1\) on the same event, so its distance from \(\mu_m\) is again exactly \(h_m\). The common subprobability \(\Sigma_m\), of mass \(T_m\), belongs below both \(\mathsf P_m\) and \(S_m=\Sigma_m/T_m\), giving their TV upper bound \(1-T_m\). This also verifies the factor convention for TV: it is the supremum over events, equivalently one half of the total absolute mass.

If \(T_m=0\), positivity of finite \(W_m\) makes \(\mu_m(\mathcal D_m)=0\); the two proper/actual laws have distance one and \(S_m\) is undefined. The manuscript treats this case explicitly. No entropy is assigned to a nonexistent normalized measure.

The proof retains repeated endpoints. An endpoint already removed in an earlier complete component has zero transition probability, rather than being silently resampled from the original graph. There is no assertion that a history with three or more components is a collection of independently sourced physical currents avoiding one another.

**Result:** CE2–CE5 are correct extensions of the credited two-step support argument using the existing arbitrary-history identity.

## 3. Endpoint domination and the conditional information

For the endpoint projection, current-kernel summation and the same variance cancellation give
\[
f_m(e)
=E_{\mathrm{successive\ fixed\ pairs}}
 \prod_{i=1}^m\frac{G_{D_{i-1}}(a_i,b_i)}{G_H(a_i,b_i)}.
\]
Terms after removal of a marked endpoint are zero. Entrywise ferromagnetic correlation monotonicity makes each surviving ratio at most one; therefore \(0\le f_m\le1\) and \(\int f_m\,dp_m=T_m\). This is a statement about the entire ordered endpoint record.

The three relevant positive densities are
\[
\frac{dS_m}{d\mu_m}
=\mathbf1_{\mathcal D_m}\frac{W_m^2}{T_m},\qquad
\frac{ds_m}{dp_m}=\frac{f_m}{T_m},\qquad
\frac{dS_m(\cdot\mid e)}{d\mu_m(\cdot\mid e)}
=\mathbf1_{\mathcal D_m}\frac{W_m^2}{f_m(e)}.
\tag{RCE2}
\]
The last formula divides by \(f_m\), not by \(f_m/T_m\). Integrating their logarithms gives exactly
\[
\begin{aligned}
D(S_m\Vert\mu_m)&=2J_m-\log T_m,\\
D(s_m\Vert p_m)&=-\log T_m-B_m,\\
\mathcal I_m&=2J_m+B_m.
\end{aligned}
\]
Since \(f_m\le1\), \(B_m\ge0\); nonnegativity of endpoint KL gives \(B_m\le-\log T_m\). The Rényi claim also follows directly from the endpoint density upper bound \(1/T_m\). It does not require a separate estimate on its variance.

The alphabets of support/endpoint records are finite at fixed graph and horizon, and all densities on the accepted support are positive. Hence these are finite integrals. Keeping raw integer-current multiplicities does not change the likelihood ratio, which depends only on the finite record; their countable multiplicities therefore do not create an unaccounted entropy term.

Relative to independent histories conditioned on being disjoint,
\[
\log\frac{dS_m}{d\mu_m(\cdot\mid\mathcal D_m)}
=2\log W_m+\log\frac{1-h_m}{T_m}.
\]
This yields CE12 with the stated sign:
\[
2J_m=D(S_m\Vert\mu_m(\cdot\mid\mathcal D_m))
\quad+\log\frac{T_m}{1-h_m}.
\]
In particular \(T_m\ge1-h_m\), as also follows by integrating \(W_m^2\ge1\). The author correctly calls this a normalized extension of PR15 and does not attribute a new reverse augmentation theorem to it.

Endpoint projections obey data processing. A complete component's number of plane contacts is not an endpoint projection, and the different-source bulk/plane likelihood in HE is not one of these conditional densities. This distinction is essential to the later calibration.

**Result:** CE6–CE12 are correct. They expose a remaining geometric information term; they do not prove that term small. The manuscript does not claim that the dimer example below realizes \(T_m\to1\) and \(h_m\to1\) simultaneously.

## 4. The real uncrowded ghost ensemble

The generating polynomial \(P_H(z)\) includes only zero-leg and two-leg complete components. In the actual two-vacuum ghost experiment, conditioning on having no component with at least four ghost legs cancels the full finite-field partition denominator. The remaining sector weights are
\[
\frac{t^m}{m!\,P_H(t/V)}\,\Sigma_m.
\]
The \(m!\) is the ordering factor for the same complete components; the original two-leg color/source convention supplies the ordered pair marks. Its sum over all records and counts is one.

For the independent marked Poisson reference, the count-\(m\) sector has factor \(e^{-t}t^m/m!\). The likelihood ratio is therefore
\[
\mathbf1_{\mathcal D_m}W_m^2/q(t),
\qquad q(t)=e^{-t}P_H(t/V).
\]
The endpoint/count ratio is \(f_m/q(t)\). This independently confirms CE15–CE17, including all normalizing constants. The quantity \(q(t)\) is this Poisson-relative normalization; it need not equal the unconditioned ghost probability of no crowding.

Because every marked component consumes a positive-source vertex, its possible count is bounded on a finite graph. The conditional law therefore has finite record support even though its Poisson reference has arbitrarily large counts. Repeating the three logarithmic calculations in RCE2 proves CE17 without exchanging an infinite entropy series. At \(t=0\), both records are empty.

The existing positive pairing estimate gives \(q(t)\ge1-\delta t^2/2\), and \(q(t)>0\) always follows from the empty sector. The KL bound in CE18 is asserted only when its logarithm has positive argument. Conditioning is necessary: a positive-probability crowding cemetery, added to the unconditioned law, lies outside the marked Poisson reference support and makes the corresponding forward KL infinite.

**Result:** CE13–CE18 refer to a correctly normalized actual finite ghost experiment and pass. They do not make the geometry independent after conditioning.

## 5. Dimer calibration: exact occupancy and its scale

I recomputed the one-dimer law from its two-spin partition function and the even/odd current sums. For \(s=\tanh k\), its two singleton component probabilities are each \((1-s)/2\), and its full-dimer component probability is \(s\). This confirms the polynomial
\[
P_H(z)=(1+vz+bz^2)^n,\quad
v=2(1+s),\quad b=1-s^2
\]
and the cumulant identity \(V=nv,\ \delta=d/n\) with the stated \(d\).

A dimer contributes nontrivially to \(W_m\) exactly when its two singleton components are both selected; its factor is \(\cosh k\). The coefficient of a given number \(r\) of such dimers is precisely CE20. The adjacent-weight ratio is
\[
\frac{p_{r+1}}{p_r}
=\frac{c}{r+1}
\frac{(m-2r)(m-2r-1)}{n-m+r+1},
\]
which proves the displayed expectation recurrence, including its endpoint where the numerator vanishes. The upper denominator bound \(n+1\) used for the lower estimate is valid for every \(m\le n\) and \(r\le m/2\). Thus CE21's lower denominator contains \(c(4m-2)\) with the correct sign. Its squeeze proves
\[
J_m\sim c(\log\cosh k)m^2/n
\quad (m\to\infty,\ m=o(n)).
\]
There is no loss hidden in a probabilistic “typical history” assertion: each deletion affects at most one independent dimer, whose full variance is \(v\). Every actual or accepted \(m\)-step history consequently loses at most \(mv/V=m/n\).

The independent disjoint probability uses a different quadratic coefficient,
\[
a=\frac{(1-s)^2}{4},
\]
because it multiplies the independent singleton probabilities before inserting any \(W_m^2\). It must not be replaced by \(c=b/v^2\). The polynomial in CE23 correctly keeps that distinction.

Using coefficient positivity at \(x=m/n\), Stirling, and
\(\log(1+x+ax^2)=x+(a-\tfrac12)x^2+O(x^3)\)
reproduces CE23's upper bound. For \(m=\lfloor n^\gamma\rfloor\), \(1/2<\gamma<1\), its negative quadratic term dominates both \(\log m\) and \(m^3/n^2\). Therefore \(h_m\to1\), while cumulative fractional variance loss tends to zero.

For the ghost ensemble the block product gives CE24. Expanding its logarithm at \(t/n\to0\) yields
\[
-\log q(t)=(\tfrac12-c)t^2/n+O(t^3/n^2),
\]
and \(\tfrac12-c=d/2\), confirming CE25's constant. The exact occupancy expression likewise gives the stated \(\mathcal J_t\) asymptotic.

**Result:** CE19–CE25 pass. They disprove extending information control to all \(m\delta\to0\) on the strength of small cumulative loss alone. Their scope is fixed-coupling induced dimers, including a choice \(k=\beta_c\), not the full critical lattice with the prescribed Gaussian source.

## 6. The genuine current count-entropy obstruction

The spatial input needed here is only unbounded plane variance per site along some radii. From the inspected HE interface,
\[
h\ge cR^{-3/2},\qquad V_\infty(1_{\Pi_R^0})\ge cR^4h,
\]
so \(V_\infty(1_{\Pi_R^0})/|\Pi_R^0|\ge cR^{1/2}\). The alternative stated using own SO12–SO13 also has the correct scaling: the translation/Cauchy–Schwarz estimate bounds \(\chi_R\) above by \(CR\,V_{\Pi_R}/|\Pi_R|\), hence \(V_{\Pi_R}\ge cR\chi_R\) when \(|\Pi_R|\asymp R^2\). This is an interface check, not a new selector proof.

The proof first fixes the planar patch and only then enlarges its free outer box until its finite variance reaches one half of the infinite-volume value. This order is valid by finite-observable convergence. It does not substitute a box of the same radius for the required exhaustion.

The finite graph construction is feasible as an induced nearest-neighbor cubic subgraph: place finitely many three-vertex normal paths sufficiently far from the chosen finite cube and one another. Every present edge retains coupling \(\beta_c\). The source \(w\) lives only at path endpoints, whereas the observation source includes a large zero-\(w\)-source cube patch. This precise mismatch is what the construction tests.

For one path, integrating the middle spin gives an endpoint pair with correlation \(g=\tanh^2\beta_c\). Its two-endpoint magnetization therefore has variance \(2(1+g)\) and normalized fourth deficit \((1+3g)/(2(1+g))\). Independence across \(n\) paths yields CE27. Cross-path mixed correlations vanish in zero field, so \(Q_{uv}\) chooses a single path. Its two path edges are forced odd by the sources, and its complete component is that path, regardless of its vacuum current. It has exactly one plane contact, proving CE28 without a support approximation.

By the unbounded variance-per-area input, the cube may be chosen so that
\[
a_n=\frac{|\Pi_R^0|+n}{V_{B_n}(1_{\Pi_R^0})+n}\le e^{-n}.
\]
For example choose the patch both sufficiently large and with variance per site larger than a fixed multiple of \(e^n\), then choose its free box. The added \(n\) path sites do not obstruct this choice.

I checked CE30's finite clearing proof independently. With the original rate \(a_n\), the exact one-root query loss is \(F_{p,A}(z)^2\). Cauchy–Schwarz over at most \(K\) remaining queried sites gives
\[
\sum_z F_{p,A}(z)^2\ge V_A(p)^2/K.
\]
Jensen after averaging the actual deletion domain gives \(-y'\ge(a_nV_p/K)y^2=y^2\). The quoted finite component-kernel identity makes \(y\) exactly the original \(Q_p\) Laplace transform, rather than a transform with a reset domain-dependent rate. This proves the bound \(1/(1+t)\). No spatial regularity of the punctured domains enters.

Taking \(t=1/a_n\) gives \(q_1\le ea_n\), while the isolated path sectors of the plane-source law give \(q_1>0\). Since the mixed-source count is exactly one, its count likelihood is \(1_{\{1\}}/q_1\), and
\[
H_{\rm count}=\log(1/q_1)\ge n-1.
\]
This diverges faster than \(\log(1/\delta_w)=\log n+O(1)\). At the specified power horizon \(T_n=\delta_w^{-1/336}\), \(T_na_n\to0\), so the bulk Laplace transform tends to one while the plane transform tends to zero.

**Result:** CE26–CE32 pass subject to the explicitly retained original-state plane-variance input. This is an actual integer-current example at uniform critical coupling, with all exterior weights present. It does not refute the source-matched, macroscopic, full-lattice entropy criterion. Holes, disconnected components, microscopic moving sources, and the enlarged zero-source observation block are material and are all disclosed in the manuscript.

## 7. Outer limits and exact checker

At fixed real \(N\), the complete Gaussian source is summable. Its finite-box spin moments and hence \(V,\delta\) converge with the original normalization; fixing a finite horizon first makes the endpoint information upper bound continuous whenever \(1-\binom m2\delta_N>0\). Taking the limsup of the finite KL values proves CE33. The ghost version has the identical positive-logarithm restriction.

This does not assert convergence of a whole component law, convergence of its entropy, an infinite-volume partition quotient \(W_m\), or a bound uniform in a simultaneously enlarged horizon. The manuscript explicitly avoids each assertion. Choosing a finite horizon separately at each \(N\) is consistent with first exhausting its outer box.

For numerical verification I copied the new checker and its two existing imported modules into a separate scratch directory and ran uv run --no-project python. The checker sums every integer current multiplicity through exact rational zero/positive-even/odd activities. Its density tests compare exact positive likelihood products, rather than approximate logarithms. The rerun reproduced the frozen JSON byte for byte:

| Verification | Count |
| --- | ---: |
| Finite graph fixtures | 4 |
| Finite horizons | 12 |
| Positive full-density factorizations | 692 |
| Endpoint domination records | 5855 |
| Conditional-information factorizations | 692 |
| Dimer coefficient checks | 195 |
| Dimer occupancy terms | 954 |

The fixtures include a zero-weight site, a cycle, disconnected dimers, independent spins, repeated endpoint marks, and cemetery histories through three steps. Dimer coefficient tests use three rational exponential couplings, several block counts through 30, and all horizons up to the block count. They check the nontrivial distinction between the accepted and independently disjoint occupancy weights.

The checker does not establish the critical selector, estimate \(\beta_c\), simulate the growing cube construction, or prove a positive critical deficit. Those are neither claimed nor required for its normalization role.

## 8. Final judgment and usable boundary

The accepted-history and uncrowded-ghost entropy decompositions are fully correct finite identities with their supports and normalizers retained. They precisely isolate the conditional component cost that endpoint domination leaves unpaid. The two calibrations show, at their stated geometric scope, why a small cumulative loss or a small same-source endpoint information budget cannot replace the missing different-source contact geometry.

The new usable result is the arbitrary-horizon and Poissonized information accounting together with real-current obstructions to two broad upgrades. It supplies no estimate making \(J_m\) small for the prescribed original critical model, and no control of HE's source-matched contact-count entropy at its clearing horizon. It therefore gives no new positive lower bound for the original normalized connected four-point amplitude and leaves the non-Gaussian conformal-limit target open.
