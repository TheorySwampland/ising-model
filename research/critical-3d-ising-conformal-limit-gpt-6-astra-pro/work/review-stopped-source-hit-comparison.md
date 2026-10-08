# Independent full-proof review of the stopped source-hit comparison

2026-10-08 UTC. Reviewer: `survey_early_unit`. The reviewer did not author either new finite theorem. This report was written in scratch; the reviewer did not edit the repository manuscript, another unit, or an external service.

## Frozen object and verdict

**PASS for the mathematical statements GP1–GP36, with their stated finite-graph, positivity, original-law, and limit-order restrictions.** All 369 lines of the final manuscript were inspected, by a full read of the original 367-line draft followed by exact inspection of every revision. The reviewed object is:

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/stopped-source-hit-comparison.md`

- SHA-256: `6078e419822822fa46c91904306c1a1053c93a7d7b32b39a6590dd7fcb1ae027`
- Bytes: 25,417; LF count: 369.
- Peer source checkpoint: `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`.

The earlier full-read draft had SHA-256 `9bfa85c610d7dd284fa2e7a5f3d6f5b024738d92ebff6518186fe1190697660e`. The author incorporated the review's normalization clarification, the free-times-plus identification, explicit finite-deletion reweighting, and the threshold-atom correction. The entire resulting diff was then inspected. The review approves the final hash above, not a moving filename.

The new finite conclusions are the cross-potential first-hit lower bound GP12–GP15 and the group source-hit comparison GP16–GP22. Their NS composition GP26 is an actual original-law lower criterion. GP29 is a positive two-vacuum connection probability for deterministic separated macroscopic supports on common critical scales in the undeleted lattice. None establishes positive average residual prediction in GP34, a positive ordinary-fold Gamma, or the full original conformal scaling-limit problem.

## 1. GP1–GP8: normalization, component factorization, and signs

The factorial-current partition function in GP1 is the normalized spin partition `2^(-|V|) sum exp(sum J_e sigma_e)`. It differs from the high-temperature polynomial in GP24. The final manuscript now explicitly defines the finite-field extension `Z_I(h)` with the same normalized spin convention. Thus no power of two or product of cosh factors is omitted in GP7 or GP8.

The connected coefficient `W_uv(C)` includes only pairs whose union connects every vertex of C. It has no division by the outer partition. On the event that a source-plus-vacuum component is exactly C, both crossing currents vanish, giving the exterior factor `Z_(H\C)^2`. For diagonal labels the source set cancels but the root remains; in particular `W_uu({u}) = 1`.

For GP7, the ghost-current switch is valid algebraically for signed boundary fields because the series are absolutely convergent and the total-current sign is unchanged by switching. On the switched avoidance event the rooted component contains no ghost. Its internal weights are nonnegative, and its exterior contribution is a squared real partition function. This proves the coefficient-one covariance formula, including u = v. No probability interpretation of signed current weights is used.

For the boundary law, `q_eta = 2^(-|A|) exp(sum_{e subset A} J_e eta_e)` and `mu_A(eta) = q_eta Z_I(h^eta)/Z_H`. Consequently

\[
 E_{\mu_A}r_C=Z_{H\setminus C}/Z_H.
\]

Averaging GP7 subtracts the square of this mean from its second moment. The remainder is exactly the unnormalized `W_uv(C)` times `Var(r_C)`, as displayed in GP8. Multiplication by nonnegative `b_u b_v` is justified. The entrywise remainder does not furnish a positive semidefinite matrix remainder for arbitrary signed target vectors; the manuscript correctly retains this restriction.

The complete-component deletion identity in GP5 is in conditional expectation. Summing its rank-one increments gives a positive semidefinite expected loss, while the remaining covariance is itself positive semidefinite. The manuscript does not assert that an individual covariance deletion is positive semidefinite. This distinction is maintained in every later application.

## 2. GP9–GP15: success convention and cross-potential lower bound

The seed order is fixed before reading the vacuum pair. Failed components avoid B, so all of B is still present when each `q_i` is computed. Exact factorization supplies the actual remaining double vacuum after each failure. HP applied with observed set B and single-spin target `t_i` gives `q_i <= p_i`. The sum of the disjoint first-success indicators has expectation h, hence `L <= h`. The realized charge is not claimed to be bounded by h.

The successful component must be mathematically deleted to form `D_*`. This last deletion is already revealed; it does not add a query or change the cost. With this convention the two telescoping identities GP13 include the successful step exactly once.

On failure all A-seeds are removed, so the terminal cross-potential is zero. On success entrywise GKS, zero extension at removed sites, and nonnegative a and b give

\[
 0\le a^TG_{D_*}b\le P,
 \qquad E[a^TG_{D_*}b]\le hP.
\]

The corresponding quadratic telescoping gives `E sum F_a^2 <= V_a`. Since `M_b` lies in the target-spin linear span, its pairing with the projection of `sigma_(t_i)` is bounded by `sqrt(q_i V_b(D_i))`. Nonnegative b permits `V_b(D_i) <= V_b`. Therefore

\[
 (1-h)P\le E\sum_iF_{a,D_i}(t_i)F_{b,D_i}(t_i)
 \le\sqrt{V_aV_bL}.
\]

This proves GP12. The argument uses Cauchy–Schwarz under `E sum_i`; it requires no finite number of integer-current count configurations and no current FKG inequality. The finite number of reached trials and the displayed second-moment bounds suffice.

Solving `h >= r(1-h)^2` gives the rationalized smaller root in GP15, including r = 0. The ratio `g(r)/r` decreases on [0,1], and its endpoint value is `(3-sqrt(5))/2`. Both the formula and the constant are correct. The terminal cross-potential argument would fail for general signed a or b, so the nonnegative restriction in Theorem 1 is necessary to this proof.

## 3. GP16–GP22: the group comparison and optimization

After the stopped deletion, continue clearing the remaining A-components only on success. On failure there are no such components. The complete clearing reaches the same `R_A` regardless of the component order. Its expected stopped variance loss is at most `V_b L` by GP14 and conditional telescoping.

Given the complete stopping record, the expected tail loss lies between zero and `V_b(D_*)`. The lower bound follows from the subsequent rank-one conditional expectations; the upper bound follows from positivity of the final covariance. GKS gives `V_b(D_*) <= V_b` for nonnegative b. Since a tail exists only on success, its mean is at most `h V_b`. Thus

\[
 e_b(A)\le\mathcal H_b(A)\le V_b(L+h)\le2V_bh.
\]

No independence of success and terminal variance is used. Neither a pathwise positive semidefinite decrement nor a positive-association claim on current support has entered this proof. This verifies Theorem 2.

For GP19, a may be real: `M_a` is measurable from `sigma_A`, and ordinary Hilbert-space projection gives `e_b(A) >= Cov(M_a,M_b)^2/V_a`. This signed freedom is used only in that spin projection, not in Theorem 1. Optimizing a is the usual positive-definite Gram inverse and gives GP20.

The matrices defining full prediction are genuine quadratic forms. With `pi_eta = P(sigma_A = eta)` and `s_u(eta) = E[sigma_u 1_{sigma_A=eta}]`,

\[
 \Pi^{B\mid A}_{uv}
 =\sum_\eta\frac{s_u(\eta)s_v(\eta)}{\pi_\eta},
 \qquad e_b(A)=b^T\Pi^{B\mid A}b.
\]

All denominators are positive on a finite finite-coupling graph. The nesting of linear observation inside full observation proves every inequality between `r_+`, `eta_lin`, and `eta_pred`. Symmetry of h permits the deterministic maximum over the two orientations.

Normalize a and b by their sums to compact simplices. Positivity gives `V_b >= sum b_v^2 >= 1/|B|`, and the analogous statement holds for a. Every objective is continuous there, so the suprema are maxima and rational vectors are dense enough to give the same values. These quantities are measurable functions of the initial graph and ports; they do not inspect the future vacuum. The use of `g(r_+)` is valid because g is continuous and increasing. The crossing point of the two scalar estimates is indeed `r = 2-sqrt(2)`.

## 4. GP23–GP27: the original NS law and its exact denominator

The NS source-average density first cancels each pair's correlation against its sourced parity partition function. For two pairs this gives

\[
 \frac{w_aw_bw_cw_d}{V_w^2Z_0(H)^2}
 \prod_e t_e^{\zeta_1(e)+\zeta_2(e)}.
\]

For a legal joint stopping cylinder, both residual parities are sourceless on the **same** edge-deleted graph D. Summing the two remaining parity fields contributes `Z_0(D)^2`, exactly GP24. This derivation confirms the cosh-factored convention and the absence of an extra `delta_w` denominator. Separately stopping each color would not produce this law.

The queried double-even padding is independent Bernoulli with parameter `t_e^2`; the unqueried padding restores the two ordinary vacuum current supports on D. NS's two marked queried components contain every nontrivial queried-support component. Hence an original connection between the two marked sides is exactly the event that one remaining vacuum component hits both port sets. Repeated physical labels and the already-joined branch are correctly retained.

The physical fourth-current identity therefore yields GP25 under the original unconditioned pair-pair source law. Applying GP22 conditionally gives GP26. The artificial value one for each optimized quantity on the already-joined branch supplies a valid lower bound there, although it does not exploit that branch's full contribution. GP27 follows pointwise from GP26 under the same probability law. It does not assume that the threshold probabilities are positive.

## 5. Fixed-source and complete-Gaussian passage

The full-current localization input is applicable to two **free** vacuums, but requires the identification now explicitly stated in the final manuscript. ADS Theorem 3.1 is initially for a free-times-plus sum. At the original critical coupling the spin state is unique. For each finite internal edge set F, the current parity Fourier character is the local spin expectation

\[
 E(-1)^{\sum_{e\in F}n_e}
 =\left\langle\exp\left(-2\sum_{e\in F}J_e\sigma_e\right)\right\rangle.
\]

Thus the free and plus parity laws coincide; their conditional count kernels coincide as well. This identifies the two-free law with the mixed law in the no-percolation theorem. A countable union over rooted vertices gives finiteness of all components. The exact fixed-path source tilt then preserves this almost-sure property, and changing finitely many edges can join only finitely many finite components. These are the precise steps in the already retained `critical-rooted-exhaustion.md`, Sections 1–4.

For a fixed source tuple, the complete rooted records retain the individual parity categories and zero crossing data, so they determine the NS algorithm and queried padding. Binary union support alone would not suffice. Finite-cylinder convergence and almost-sure finite rooted components give total variation convergence on the countable record space. No uniform tail estimate in source separation is assumed.

For a fixed record, deleting F from the spin graph multiplies the original spin law by the bounded strictly positive local density proportional to `exp(-sum_{e in F} J_e sigma_e)`. This proves convergence of all finite residual marginals. A fixed finite vertex deletion follows by removing all incident edges and then restricting away the isolated deleted spins. In the present cubic graph this is still a finite edge modification.

The limiting finite spin marginals have full support. Thus the Gram inverses are continuous, and every entry of the prediction matrix displayed in Section 3 of this review converges. On the fixed coefficient simplices, the denominator lower bounds and finite-dimensional matrix convergence make convergence of all GP21 objectives uniform. Their maxima consequently converge.

Since these maxima remain in [0,1], a finite-family truncation of the record space passes their averages. This proves the infinite-law GP26. **The corrected text then derives GP27 under the limiting law.** It does not pass discontinuous indicators across a possible threshold atom. That correction is necessary for the stated reasoning and has been verified in the final hash.

At a fixed real R the Gaussian source is summable. Its finite-source endpoint law is exactly the full law conditioned on both endpoints lying in the cutoff, and for two pairs the conditioning probability is `(V_cut/V_R)^2`. The total variation error in the manuscript is exact. Once the tuple and record are fixed, the optimized residual quantities do not depend on source coefficients. Boundedness passes the averages; deterministic source tails pass the second and fourth spin moments. Only after this passage may R vary. This verifies the full original Gaussian-source statement without a pure-power or SQ premise.

## 6. GP29–GP33: an unconditional full-lattice critical corollary

The entire peer `block-correlation.md` was read, and its common-scale proof was independently reconstructed. ADC v4 Proposition 5.1, Definition 5.11, and Theorem 5.12 have the required nearest-neighbor scope in dimension greater than two. The critical correlation length is infinite. Only P1/P4 and MMS are needed; no four-dimensional triviality theorem or power assumption is imported.

At a regular radius, the annular sum bounds `G(R e_1)` from below by `a_* chi_R/R^3`. MMS extends this to every shorter l1 displacement. One fixed dyadic K covers every displacement between the fixed supports. The lower coefficient sums yield GP32. Exact unit-block pair counting and the L2 triangle inequality for translated blocks yield `V_i <= p_i^2 L^3 chi_R`. Division gives GP33. The scale set is common to the entire fixed finite family.

To pass the finite group inequality, first fix L, hence finite seed sets. For an inner window containing the seeds, an A-to-B connection not realized inside the window requires an A-rooted component to reach its inner boundary. The latter event is a finite-edge cylinder. Its infinite-law probability tends to zero as the window grows because the finite collection of root components is almost surely finite. Local convergence therefore passes the full hitting probability through true free outer boxes. The fixed finite spin covariances pass separately. GP19 now yields GP29.

The order is outer-box limit at fixed L, then growing localization window as necessary for that fixed L, and only afterward L along the common regular dyadic set. A source-uniform component radius estimate is not needed. The paths can leave every prescribed macroscopic box. The proof establishes neither confined-box crossing nor residual-graph covariance positivity.

## 7. GP34–GP36 and the stated limitations

GP34 is a sufficient original-law lower premise, not a theorem of the paper. Its full-prediction variant and fixed-threshold positive-probability variants are also sufficient. The manuscript correctly refuses to replace residual correlations by larger full-lattice correlations or to condition the source law on the desired collision.

The three-vertex path in Section 7 genuinely refutes the entrywise version of GP36: clearing the middle observed vertex always disconnects the two target leaves, while `G(u,v)>0` and `h<1`. This does not refute the quadratic-form version, whose diagonal terms matter. The two proposed finite strengthenings and the general root converse remain unproved. Their open status does not affect GP16.

The warning about ordinary-fold Gamma is correct: a lower bound on delta does not reverse the existing inequality `delta >= 4 b_beta Gamma`. Likewise a Binder lower bound alone would not establish the original pure-power normalization, full-sequence uniqueness, final OS conjunction, or Möbius covariance.

## 8. Dependency and verification ledger

The following are the actual mathematical reading boundaries. A peer's review label was not used as a proof.

| Input | Direct reading boundary and role |
| --- | --- |
| Original HP, `work/current-hit-prediction.md` | Finite conventions, full signed-field proof, prediction remainder and nonnegative targets, complete clearing matrix proof, and Hellinger direction: lines 1–330 freshly rechecked. The remaining special-case/limitation material had been read in the earlier survey; it is not required for the new theorem. |
| 3.3.4 NS, `work/native-two-parity-stopping-batch14.md` | All 266 lines freshly read. The joint parity cylinder, queried geometry, padding, original fourth normalization, and fixed-source/full-Gaussian passage were independently reconstructed. Its CK multiseed bound is not a premise of GP16 or GP26. |
| 3.3.4 FH, `work/native-first-hit-prediction-cost-batch15.md` | All 309 lines read in the prior continuation and freshly rechecked. GP uses its predictable first-hit convention and L <= h; its higher moment and cloud results are not needed for the new bounded criterion. |
| 3.3.4 block correlation | All 330 lines read. Lines 30–173, Lemma 1 and Theorem 2, were independently reconstructed. Its later Gaussian comparison example and field-limit discussion are not premises here. |
| Own `work/critical-rooted-exhaustion.md` | Sections 1–4 read for the critical measure identification, local parity character, exact fixed-path density, and countable finite-rooted-record total variation proof. Later numerical/corridor applications are not used. |
| 3.3.2 NP, `work/native-prediction-hit-kernel.md` | Section 7, especially 7.1–7.3, reread for finite marginal positivity, parity-aware native localization, and expectation passage. The entire earlier source-resolved diagram chain was not re-audited as a premise. |
| ADC, arXiv:1912.07973v4 | Primary page directly opened: §1.3 critical length, §5.1 Proposition 5.1, §5.6 Definition 5.11 and full Theorem 5.12 proof. The dimension-four main theorem was not used. |
| ADS, arXiv:1311.1937v3 | Primary page directly opened: Corollaries 1.4–1.5; Proposition 1.1; Theorem 2.3 R1 with its parity/count construction; the mixed law in §2.3; Theorem 3.1 and proof; Proposition B.1. Critical continuity and no-percolation are imported established theorems, not re-proved by finite experiments. |

Retained file SHA-256 identities at the peer checkpoint:

| File shorthand | SHA-256 |
| --- | --- |
| HP | `d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc` |
| NS | `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911` |
| FH | `18010da37662466f1f0bb63762fb6434063017f3f79c87dde930c53de8318151` |
| Block correlation | `1ed02135c6485a4d36e0c5bb691a70fc561fb11c350617acf0777781d2ecb7dd` |
| Critical rooted exhaustion | `cb155da3998c6a3e50f5e17fbcbfa2f643a273e580240ce64a0e8b829ecbb8fe` |
| NP | `3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70` |

Primary URLs: [ADC v4](https://arxiv.org/html/1912.07973v4), [ADS v3](https://arxiv.org/html/1311.1937v3). Exact primary theorem and web-reader line locators, with a longer standalone fixed-seed passage proof, are also recorded in the separate scratch `full-block-hit-review.md`.

The reviewer did not rely on, rerun, or certify the implementation of the author's 12-case checker. The parent reports executing it successfully. That finite check calibrates examples; it is not the graph-uniform proof, the critical current-localization theorem, or evidence of a positive critical residual average. No paper outside the named reading boundary is claimed to have been freshly inspected, and no priority claim against uninspected literature is made.
