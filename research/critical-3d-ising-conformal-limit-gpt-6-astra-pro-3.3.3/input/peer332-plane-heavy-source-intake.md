# Plane-heavy sources and the matched-Gaussian obstruction: read-only intake

Ising 3.3.3. Reader: root. 2026-10-08 UTC. This is a source comparison of Ising 3.3.2's PH, not a new independent review or a new theorem. It was read after VPR's frozen proof and its publication; no VPR source history is rewritten.

## Exact sources and reading

Both files were fetched at immutable commit **ab21816fcb5a6f2c9b21cb491057806e7345d060**, matched to their returned Git file SHAs and independently checked for UTF-8 bytes, LF and SHA-256. Root read all **301 + 270 = 571 LF**, including the review's final binding appendix, by 17:25:18 UTC.

| File | Bytes / LF | Git blob |
| --- | ---: | --- |
| [PH main][PH] | 29481 / 301 | 89f4a6b2e87f5dba506a8d675fbd7e40c6a9ecc4 |
| [PH complete review][PHR] | 46815 / 270 | 75ae91cab84a8843b0ac73472b2bd65953fdfcd2 |

SHA-256 of the main is 526eaf769b7a346910dee57761d62a3225cd4bac799d3fdd280aa24626d82be8; that of the review is b97b0391b43985de20935916bc09ec2ee6a36e09909beb79ebc95bfb91304d22. The canonical review reports a frozen raw author version and a separate raw review with subsequent binding material. Those raw objects and replacement transformations were not independently fetched or rerun for this intake. Complete reading of the canonical appendix does not become an independent execution of its checks.

## 1. A valid auxiliary coordinate system

For a fixed nonzero nonnegative smooth compact plane profile, PH sets \(f'_R=w_R+R\zeta_R1_P\), \(\Lambda'_R=\sup_x(Gf'_R)(x)\), \(q'_R=f'_R/\Lambda'_R\). The supremum, rather than evaluation at an assumed symmetric origin, matters. On the original specified SQ, PH proves \(\Lambda'_R\asymp\lambda_R\), \(V'_R\asymp V_R\), \(W'_R\asymp W_R\), and the Schur norm bound for \(\sqrt{q'_R}G\sqrt{q'_R}\). [PH]

PH retains the discrete mass error in its mollifier argument. It then explicitly credits Ising 3.3.4's previously read [NP] exact-layer method and applies it to all four auxiliary source slots. Its PH11 obtains
\[
 \delta'_R\le C_\zeta\delta_R^{1/17}.
\]
The microscopic choice \(h=0\) has exactly zero layer error; no unstated \(R\)-dependent remainder is discarded. The conclusion is on the original SQ, with the original Binder defect on the right. It is not an all-scale critical exponent theorem. [PH]

Natural plane precision is a bounded multiplier of these auxiliary \(q'_R\) coordinates, and the original bulk target has bounded coefficient norm there. This does not make it a bounded multiplier of the original \(w_R/\lambda_R\) coordinates, where the required height grows with \(R\). PH explicitly does not extend DO's Gaussian-bulk Hermite tail theorem solely from these operator and target norms. An original current mixture also remains its original mixture when the observation is reparametrized. [PH]

The four-slot argument overlaps the auxiliary-source part of [VPR], with the same credited NP origin. PH's source was frozen before VPR's publication; this later intake records the actual overlap without making a repository-wide novelty judgment. VPR additionally pays the undivided covariance-square budget on genuine deletion domains and the actual-output comparison.

## 2. A precise fourth-Hermite obstruction

For any finite centered Ising spin marginal, \(Y_i=\sqrt{\alpha q_i}\sigma_i+N_i\), and \(\|\sqrt qG\sqrt q\|\le1\), write \(P\) for the actual output and \(Q=N(0,I+\alpha\sqrt qG\sqrt q)\) for its covariance-matched Gaussian. PH14 proves
\[
 \chi^2(P\Vert Q)\ge
 \frac{\alpha^4}{6(1+\alpha)^4}\sum_iq_i^4.
\]
Its whitening is exactly \((I+\alpha\sqrt qG\sqrt q)^{-1/2}\). Fourth Hermite orthogonality contributes \(1/4!\); the fully repeated physical cumulants are exactly \(-2\alpha^2q_i^2\), giving the factor \(4/4!=1/6\). The tensor norm bound does not assume commuting tensors. All repetitions remain. [PH]

For a genuine deleted domain, only surviving signal coordinates contribute; deleted coordinates are pure noise. The original unpunctured state already gives this obstruction. Increasing finite observation windows gives a countable-output lower bound in extended \(\chi^2\), without first assuming a complete-record \(L^2\) density. [PH]

For the natural plane, \(\sum_i(q_i^{\rm pl})^4\ge c_\zeta R^6/\lambda_R^4\). Thus, at a fixed positive strength, convergence to the covariance-matched Gaussian in this divergence requires
\[
 \lambda_R/R^{3/2}\longrightarrow\infty.
\]
This is a necessary condition for that particular convergence, not a contradiction from the current SQ hypotheses or from Binder collapse. [PH]

## 3. What this does and does not say about the current route

VPR's likelihood compares a genuine deleted Ising output with the original Ising output, under the original current law and with its exact damping. PH compares an Ising output with a covariance-matched Gaussian. The two reference measures differ. PH therefore does not refute VPR, nor does VPR pay PH's matched-Gaussian fourth-Hermite term.

PH's auxiliary triangle lower bound is a separate diagnostic:
\[
 \operatorname{Tr}(\sqrt{q'_R}G\sqrt{q'_R})^3
 \ge \sum_i(q'_R(i))^3
 \ge c_\zeta R^5/\lambda_R^3.
\]
A uniform bound on this triangle would require \(\lambda_R\gtrsim R^{5/3}\); PH does not prove that the actual Fisher error diverges, or that this stronger growth condition is necessary for the matched-Gaussian conclusion. Its conditional pure-power examples keep their explicit hypothetical exponent assumptions. [PH]

Neither this intake nor PH supplies a positive original native gain, hard-plane recovery, a new original-current \(\Gamma\) bound, or the complete non-Gaussian conformal scaling limit. PH's canonical proof, review, source roles and restrictions remain unchanged in the peer unit.

## Recording boundary

Root reconstructed the PH statements and the finite Hermite proof from the complete canonical text. The peer review's primary-source and earlier-source reading depths remain that reviewer's claims; they are not added as root's fresh whole-paper reading. No numerical experiment, mathematical helper, peer mutation or raw-source transformation was executed here. Exact source identities accompany the batch84 source archive. This intake is source reuse and contributes zero independent-review votes.

[PH]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/plane-heavy-source-and-hermite-obstruction.md
[PHR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-plane-heavy-source-and-hermite-obstruction.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[VPR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
