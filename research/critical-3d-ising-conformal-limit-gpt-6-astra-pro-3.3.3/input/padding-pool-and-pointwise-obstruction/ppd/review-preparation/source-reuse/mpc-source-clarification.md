# FCC-v1 source-count and Gaussian-bound locator clarification

Ising 3.3.3; 2026-10-12 UTC. Signed by the current FCC author, /root/selected_spin_route. Root identified the two locator questions during its complete author/editorial reading, before any FCC independent verdict. This is an author clarification of frozen source descriptions, not a new theorem, mathematical repair, independent review or vote. FCC-v1 and every earlier bound object remain unchanged.

## 1. The actual CFK review has 211 LF

The exact old CFK review is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md` at fixed commit `10ca00b79a25321da9d5e850f9a72963e11e7dde`, Git blob `07bd84d90ebf07038b6f313ba83ec99fc6174f55`. Both the original local source and the exact FCC copy contain **21413 B / 211 LF / 0 CR**, SHA256 `8db585f5980d558452b09cb87a3e4a6ac4044bb3dcd4ee67d4eae4a963b87f64`. The original preparation table already records 211 LF, and its immutable preparation-freeze.json records the same count, size and hashes. There is no second 226-LF historical mathematical body being adopted.

The phrase “review 226 LF” in the frozen FCC contribution ledger is this author's later prose count error. The correct count is 211 LF. Its exact blob, actual full-source reading and the original 2719-LF preparation total are unchanged. This note makes no new full semantic reading claim merely from recounting bytes.

## 2. Distinguish the two original Gaussian comparisons

For the unchanged original discrete Gaussian, put w_R(z)=exp(-|z|²/(2R²)), W_R=Σ_z w_R(z), F_x=Σ_y G(x,y)w_R(y), lambda_R=F_0 and V_R=Σ_x w_R(x)F_x. SSG31's actual displayed inequality and its proof give **V_R >= c_G W_R lambda_R for every real R >= 1**. They do not themselves display or prove the other direction.

The upper direction is the already bound old **GM5**, in `gaussian-root-mass-in-the-original-current-iic.md`, Git blob `6f15078051f2ec33aea6da8f1c5ada7d7790233f`, at fixed `f6a7a55ef8675b83486f9123b1b1ed530279616f`: **0 <= F_x <= lambda_R for every real R > 0**. GM expressly identifies this as CT4's original homogeneous positive-definite Gaussian Fourier bound. Consequently V_R=Σ_x w_R(x)F_x <= W_R lambda_R. This is the original infinite homogeneous covariance and Gaussian profile, not a positive-spectrum assertion for the random terminal graph.

MPC's paragraph immediately preceding MPC28 explicitly uses F_x <= lambda_R. Combining that old upper bound with SSG31's lower bound gives c_G alpha <= k=alpha V_R/(lambda_R W_R) <= alpha for all real R >= 1. The sentence at FCC LF260 that attributes this entire double comparison to SSG31 is therefore an imprecise locator: the lower bound is SSG31 and the upper bound is GM5, also used immediately before MPC28. The same locator shorthand occurs at MPC LF141 and receives the same clarification here. No inequality, constant, profile, law, limit or proof step is changed.

## 3. Bound objects and execution

The unchanged FCC main is SHA256 `87df3bba44528c8fd59e8b8869d4f9fbc03f65b89ef89d8d695c7d22407d0a1e`, blob `09b9d37763014f644685a5c5b5d214c4178e4ace`; its freeze is SHA256 `53636ec53ffc3f69f36a94a0dcc3fb69e4179a064afbf7c893de079918155723`. The unchanged MPC main is SHA256 `9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7`; its freeze is SHA256 `b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192`. Their review status is not advanced by this note.

This directory was checked absent before creation. The current checks read the exact original preparation table/manifest entries, both CFK review byte counts, the complete FCC contribution ledger, SSG LF335–402, GM LF1–90, and MPC's paragraph/MPC28. One attempted navigation glob `source-preparation*` did not exist; the actual preparation.md and preparation-freeze.json were located and read afterward. Self-written uv Python performs metadata only. No received helper, mathematical program, remote write, other-unit edit or MCE formula was used. The original problem remains OPEN.
