# Independent review of the finite vacuum-clearing resolvent

Review date: 2026-10-08. Unit: Ising 3.3.1. Reviewer role: a separate non-author investigator. The reviewer received the proposed argument during its development, independently reconstructed the finite algebra, challenged its sign and filtration requirements, and read the complete frozen manuscript. This is mathematical peer review, not a formal proof-assistant certification or a literature-priority assessment.

**Verdict: the finite claims (VR1)–(VR19) pass this review under their stated hypotheses.** The original-source critical reduction is a separate theorem, reviewed in [review-selected-plane-nonlinearity-bound.md](review-selected-plane-nonlinearity-bound.md). No positive excess or non-Gaussian scaling limit follows from the finite upper bound alone.

The reviewed [author manuscript](vacuum-clearing-resolvent.md) has SHA256
`0840b77eb7ae316ed9f4a6c63f34000d725df047adafdd79a66016501e28871b`
and Git blob `e02e8a7c014afab2e583b50e19cfcc91d3acfbdc`. The source record is [vacuum-clearing-resolvent.json](../input/sources/vacuum-clearing-resolvent.json). The hash covers the concurrent-result attribution in Section 9 as well as the proof.

## 1. Scope, records, and conditional law

The theorem is finite: an arbitrary finite free zero-field ferromagnetic Ising graph with finite couplings, arbitrary nonnegative site rates, a deterministic observing source, and a finite time horizon. Disconnected graphs, zero couplings, zero rates, missing coordinates and source extinction are permitted. Positive-source upper bounds require nonnegative observing coefficients. The exact matrix remainder and its nonnegativity also permit signed coefficients.

The experiment samples one original pair of independent full sourceless currents and independent first-arrival exponential clocks. Revealing complete components leaves a fresh double-vacuum law on the induced remainder, conditional on the complete component record. An unremoved root necessarily has an unarrived clock; exponential memorylessness therefore gives its original rate. Queries at already removed vertices have no further effect. This justifies the stated finite-state generator. It is not the source-biased Q_w deletion history, and it is not a posterior spin experiment.

The covariance C_D is positive semidefinite after zero extension. GKS gives entrywise monotonicity under induced deletion. An individual covariance drop need not be positive semidefinite. The proof uses the first two statements, never the false third one. It retains fixed observing coefficients even after their vertices have disappeared.

## 2. Replica polarization and the mixed loss

The reviewer independently expanded the rooted replica identity through fourth order. Its second coefficient gives the rank-one mean covariance drop. With D_w=-kappa_4(M_w) and U_w(u)=-kappa_4(M_w,M_w,M_w,sigma_u), its fourth coefficient gives precisely

    E D_after = D_w + 6 E(Delta V)^2 - 4 F_u U_w(u).

Substituting w+t e_v gives [t^2]D=12 F_v^2,
Delta V(w+t e_v)=Delta V+2t Delta F_v+t^2 I_v, and
[t^2]U=6 F_v G(u,v). Combining this coefficient equation with
E Delta F_v=G(u,v)F_u gives exactly

    E(Delta F_v)^2 + E[Delta V I_v] = G(u,v) H_w(u,v).

Here I_v is the indicator that v was deleted, not the indicator of its survival. The coefficient and sign in (VR9) are correct. On a nonnegative observing source, Delta V is nonnegative by entrywise GKS, so (VR10) follows with constant one. Dropping the second term is not justified for arbitrary signed observing coefficients.

The diagonal u=v gives F_u^2+F_u^2=2F_u^2. An absent v gives zero in every term, because the covariance diagonal is the survival indicator after zero extension. Repeated marks therefore introduce no missing factor. The deletion source e_u has variance one whenever u is alive, even when the observing source has become extinct; no vanishing observing normalizer is divided out.

## 3. Resolvent algebra, generator, and signs

The identities in Section 3 can be derived without C^{-1}. For positive semidefinite C and E, the nonzero eigenvalues of AC agree with those of A^(1/2)CA^(1/2); thus I+sAC is invertible for s>=0, including singular C or zero rates. Direct resolvent subtraction gives the bilinear difference h_s(C)^T(E-C)h_s(E). A second subtraction gives (VR11), whose inverse is evaluated at the post-query covariance E.

The remainder is nonpositive without an order assumption on E-C. Its first variation is h_s(C)h_s(C)^T, and its time derivative is -h_s(C)^T C A C h_s(C). These signs are consistent with the choice of backward time s=T-t.

At a pre-query state, h_s(C) is predictable. The rooted rank-one mean drop cancels the backward time derivative exactly after summing rates. The remaining drift is the negative square in (VR11). At time T, q_0(C_T)=V_T. Dynkin's formula thus gives the positive error (VR13) with the prefactor T-t and with the post-query inverse inside the conditional expectation. Neither replacing that inverse with a pre-query inverse nor selecting the regression coefficients after the query would be legitimate; the manuscript does neither.

There are at most finitely many effective component deletions, finitely many covariance states and bounded coefficients on each fixed time interval. The stated expectation calculation needs no unproved stopping-time or uniform-integrability passage. This proves (VR2) for signed as well as nonnegative observing sources.

## 4. Envelopes and annealed contraction

Under T r_* K<=1/2, every additional AC_D factor in the plane-supported Neumann expansion costs at most r_*K in the plane supremum norm. Its first term is bounded by r_*F_*. Hence (VR14) holds in every induced remainder with the same deterministic W.

For any all-state envelope |h|<=W, entrywise positivity of Delta C gives |Delta C h|<=Delta C W. The inverse in the squared remainder has operator norm at most one. Applying (VR10) to W consequently gives the two rates r_u r_v and the mixed response in (VR15). A positive inverse, a positive h, and a positive semidefinite Delta C are not required.

The required annealed contraction concerns the four fixed nonnegative observing sources W,W,e_u,e_v, under deletion source e_z. It is the direct mixed component exchange, not a coefficient comparison extracted from a diagonal inequality. At each query it gives a supermartingale for H_{W,D_t}(u,v). Combining this with G_D<=G_H entrywise gives the original-graph product budget. The integral of T-t is T^2/2, so the coefficient in (VR5) is correct.

The all-state version of (VR5) is valid at any fixed finite T once an appropriate fixed nonnegative envelope has been provided. The finite note does not prove that such an envelope has a small original fourth defect. This distinction is essential and is made explicitly.

## 5. Actual posterior sandwich

The deterministic-coefficient linear space, the mask-dependent linear space and the full posterior space are nested. Their projection energies give (VR16). For nonzero reveal probabilities, the variables 1_{u in B}sigma_u/pi_u have covariance G+diag(pi_u^{-1}-1), and their covariance with the target is G w. The diagonal noise is strictly positive at each finite positive rate and finite nonzero T. This verifies the finite regression formula directly.

The precision S=diag(pi/(1-pi))=exp(TA)-I dominates TA. Matrix inverse order on I+C^(1/2)SC^(1/2) proves (VR17), without inverting C itself. Zero rates are omitted, and T=0 follows by continuity. This calculation is valid for signed targets as well.

The upper posterior comparison uses a different input. For each deterministic mask B, the current-hit identity is P_xy(B)=H_xy(B)-S_xy(B), where the remainder is entrywise nonnegative. Complete double-vacuum clearing realizes H(B)=G-E G_remaining. Contracting against w_x w_y>=0, and only then averaging the independent mask, gives P_T<=H_clear. The spin record is not identified with the current record. Entrywise positivity of S does not imply its positive semidefiniteness, so the upper comparison is not extended to arbitrary signed targets.

Thus the complete chain and both nonlinear prediction-risk upper bounds in (VR19) follow. In particular, positive total clearing loss is insufficient: the upper bound concerns its excess over the Gaussian resolvent explained variance.

## 6. Sources actually inspected and concurrent attribution

At pinned commit `c43ae475f14f17af9cc6b4c0423f2657e66ce0ae`, the reviewer fetched and read the following inputs, and reconstructed the indicated arguments:

| Path | Blob | Review scope |
|---|---|---|
| `research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md` | `be85bd3cfddb178eba4159f32a548f4b1445fdb7` | Complete-component positive activity argument and the direct four-source exchange (8a), including repeated and absent coordinates. |
| `research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-variation.md` | `35959933d88594eedba15bcfaa181e128930151d` | Rooted replica identity, complete-record filtration and mixed annealed contraction. |
| `research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md` | `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da` | Equations (6)–(15), including the signed-field component calculation and nonnegative partition-ratio variance; complete clearing (15b)–(15c); fixed-support outer-limit explanation. |

The erasure precision identity was independently calculated above. This review does not claim a fresh full audit of the separate sparse-observation manuscript mentioned for attribution in the author's source table.

For the publication-time comparison, the reviewer also fetched unit 2's `msg/plane-clearing-covariance-flow.md` at `713d2ff2239603eeda2f7e7d6db992c04ad1352b`, verifying blob `66566341d21826c4fd66ad997d9620541afd47cc`. Targeted reading checked its mixed identity (3), adapted ridge (51)–(52), sharper trace estimate (53), smoothing discussion (54)–(56), and backward mean-gap formulas (58)–(61). Its (3) is the same mixed-root identity, and (58) is the same positive backward-resolvent mechanism. Its stated original-defect bound (59) and growing-time consequence are stronger on its specified critical class. This review does not independently certify that entire long peer manuscript, its separate review, its selector, or its all-strength appendices. The manuscript correctly credits the overlap and makes no claim of first discovery or superiority over that result.

## 7. Computation and final boundaries

The [exact checker](../checks/check_vacuum_clearing_resolvent.py) and [report](../output/vacuum-clearing-resolvent-checks.json) provide finite calibration. The report records PASS for six graphs, 84 induced states and 34,729 rational assertions, with separate spin sums and full-current edge-class sums. The coordinator reported an independent rerun; this reviewer read the report's scope and relevant assertion categories but did not perform an additional run. The counterchecks include a covariance drop with negative principal determinant and a signed resolvent vector, which test two material proof hazards.

These calculations are not an integration of every finite-time exponential expectation, an all-graph proof, or a critical-limit verification. The algebra and component arguments above supply the mathematical reasoning. No actual-spectator strengthening, disputed fourth-defect coupling monotonicity, or random-current FKG assertion is used.

The finite theorem remains an upper bound on a positive resolvent excess. It proves neither a positive macroscopic jump nor a nonzero original-source non-Gaussian amplitude, and discharges none of the full original O1–O5 obligations.
