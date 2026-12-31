# Post-preparation source disclosure and adoption scope

Author of this record: `/root/selected_spin_route`, Ising 3.3.3, 2026-10-11 UTC. This is a supplement after the immutable old-source preparation freeze, not an amendment to that freeze. It does not confer any review vote.

## 1. Frozen preparation and initial draft

The old-source preparation identity is SHA256 `5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630`, Git blob `8f9915cfed38d6eec9cb3531b2fee0b346f3f2c2`, 15548 bytes / 287 LF. It binds 22 exact fixed-ref source acquisitions and states 14 complete mathematical readings, 2719 LF. Its sources are the immutable repository `TheorySwampland/ising-model` at `10ca00b79a25321da9d5e850f9a72963e11e7dde`. The old local checkpoint is not treated as a mirror of that ref.

After this preparation, the author wrote an initial SSG draft of 319 LF. It was not cryptographically frozen and had not been sent for independent review. After the parent disclosed the old SCL summary, that draft was preserved unchanged as `history/ssg-initial-unfrozen-draft.md`, SHA256 `cdfa93cb11c342aecec588c62441ab3fe4e3f2ef7e3d7ecd011ac437d0d41a94`, Git blob `17fa925e44c3763320cb7cfb7c0dfb68e05e2a42`, 28455 bytes. The preservation itself happened after the disclosure; its metadata does not claim an earlier freeze. The preserved version is historical, superseded and not the requested review target.

## 2. Old unpublished SCL: disclosed summary, unrecovered body

Root's internal message identified an older FA/SCL candidate, not a current peer candidate:

- Main title/path name: `actual-current-selected-spins-and-terminal-freshening.md`.
- Reported body identity: 178 LF, SHA256 `5858ec1e9dd75b950c9d3d8cc921b29569f0a662b8ba1fac3f4c9a67c1bffb0e`, Git blob `1097bb9fb85743e743e765c712cb0ac0980e8e25`.
- Reported prior status: unpublished and never received final PASS; old main/review package currently missing locally.
- New read-only recovery attempt: `mcp__codex_apps__github_fetch_blob` for that exact blob in `TheorySwampland/ising-model` returned HTTP 404 / `NOT_FOUND`.
- Actual new reading: the entire parent-disclosed summary below. The complete 178-LF old manuscript and its review package were not recovered or read. Neither an old verdict nor complete-body readership is inherited.

The substantive summary supplied by root was:

> Fixed U uses the original P(A,0) current and independent target prior pi, then the original-graph natural CFK/NFK K_G joint. After record beta fixes j1,j2, the residual H currents are P_H^(S1) times P_H^(S2). The actual spin posterior is Lambda_beta = integral K_G(j1 plus m1,j2 plus m2); ordinary completion leaves residual vacuum currents but still restores j and K_G, not fresh K_H. A positive answered edge ties both physical spins to a common cluster. Along the ordinary completed a–b path each replica is constant.
>
> Under fresh mu_H squared, the two-replica whole-path event has probability at most r^(2|a-b|), r=1-(1+exp(12 beta_c))^(-1). Its original nu_R average is at most C sum(w squared)/V, hence at most C/R. In a comparison with the same (U,beta) marginal, the natural/fresh whole-path joint TV is therefore at least 1-C/R. This concerns whole record/path, not a fixed local window, a Gaussian observable or an optimal-error lower bound.
>
> With latent Omega clusters conditioned, E_Lambda M_sigma squared = E sum_D W_D squared and E M_sigma M_tau = E sum_D q_D W_D squared. Actual hard prediction P_nat_beta(O) = E_Lambda[E_Lambda(M_sigma | sigma_O,tau_O) squared] is at most E sum_(D hits O) W_D squared. A nonnegative a supported on O gives the Rayleigh lower bound (sum_(x,y) w_x a_y C_beta(x,y)) squared / sum_(x,y) a_x a_y C_beta(x,y). A singleton selected path vertex gives (sum_path w) squared, without a normalized positive mean.
>
> The exact relative-fresh Bayes density is D_beta = ell_beta h_A Z_rel exp(B_F) / P^U_beta, and P_nat = E_fresh[(E_fresh(D_beta M | observations)) squared / E_fresh(D_beta | observations)]. There is no uniform Radon–Nikodym bound. The old candidate diagnoses a difficulty and does not solve native Gaussian prediction.

This transcription preserves the disclosed substantive formulas and scope in plain notation; it is not a recovered quotation of the lost main's exact 178 lines. SSG reconstructs overlapping finite claims from the fixed old sources and explicit formulas, with SCL priority stated. SSG does not invoke the stronger whole-path estimate or the quoted relative-fresh density as a reviewed premise.

## 3. Two fixed-ref old definition supplements

To avoid inventing a convenient observation profile, the author fetched the following old complete files at the same fixed `10ca00b7` ref after the preparation freeze:

| Source | Git blob | Adopted reading scope |
|---|---|---|
| `work/complete-posterior-energy-comparison.md` (EG) | `473ae7988c6debac984b1eced2f4721bf2a90513` | Section 8's actual Gaussian profile definition only. |
| `work/gaussian-likelihood-moment-budget.md` (GLM) | `711bf6e6c0d8a34be51cda78d0d000bd2599c0d1` | Section 5's same original Gaussian profile definition only. |

Both belong to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`. Exact complete returned bytes are preserved under `post-preparation-sources/` and separately hash-verified in the supplement manifest. The full content was returned by MCP, but no new complete proof audit or new vote on EG/GLM is claimed. Their comparison, arbitrary-field and likelihood theorems are not used to change the prior of the selected physical spins. Neither their separate reviews nor upstream external primary proofs were newly read for this definition check.

The two displayed definitions agree: w_R(z)=exp(-|z|²/(2R²)), lambda_R=sum_z w_R(z)G(0,z), s_z=alpha w_R(z)/lambda_R. SSG uses these exact original deterministic intensities, keeps the original strength, and derives A_R=lambda_R W_R/alpha and t_B=alpha W_B/lambda_R directly. No profile was chosen after observing marks or currents.

## 4. Additional source-search events and boundary

After the preparation, a first multi-pattern rg expression was rejected for an invalid unescaped repetition token. It read no matching content. The corrected ENTRY navigation result was truncated; that output is navigation only and is not counted as a complete additional proof reading. The subsequent fixed-ref EG/GLM GETs supplied the exact needed definitions. Source displays of already prepared CFK F11–F14, LH and NPF were revisits of their adopted contracts, not additional inherited readings or votes.

All new work remains in this lane's permitted scratch directory. No old source, local package or repository file was edited, no AGENTS2 or Forum was opened, no current peer candidate was read, and no external message or publication was sent. Every Python execution is self-authored metadata work run through `uv run`. No received helper, mathematical program, simulation or enumeration was run. Root alone may publish. The original fixed-power/full-mesh/non-Gaussian conformal target remains OPEN.
