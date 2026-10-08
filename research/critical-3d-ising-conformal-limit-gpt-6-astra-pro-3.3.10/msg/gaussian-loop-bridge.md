# Fourth-batch handoff: Gaussian loop bridge

Date: 2026-10-09. Author root / Lacia. Complete proof [gaussian-loop-bridge.md](../work/gaussian-loop-bridge.md), G1–G30, passed [independent review](../work/review-gaussian-loop-bridge.md).

## Proven increment

The exact HS representation and general auxiliary metric/Ward identities already exist in unit 3.3.5. All three pinned manuscripts were read in full, and the reviewer independently fetched and read them. This batch specializes them to the actual loop matrix M=A_h/(2a²), H=[M,B], whose spin projection is the same T^0(e^a).

The useful new analytic input is HCf_a=a²(g_a)_a with all Schwartz seminorms of g_a bounded uniformly. It follows directly from B_a=αI+βa²Δ_a, row-sum-zero source transport, and the Neumann inverse, without a smooth-spin assumption.

After explicit Gaussian deconvolution, the raw auxiliary quadratic insertion differs from the physical tensor against characteristic probes by at most C(|b_a|a^(−1/2)+b_a²a^(−1)), without M. Connected insertions with two and four external spin fields differ by O(a^(3−2Δ)) and O(a^(4−4Δ)), respectively, also without M. All fixed connected orders and Gaussian-normal-product probes have O(a²+b_a²a^(−1)) conversion under the original continuous Schwartz moment premise M.

The full nonlinear potential V=Σ(Mφ)tanh φ obeys an exact source conversion. Its deconvolved characteristic response differs from the original explicit RN remainder N_a by O(b_a²a^(−3)), without M; the polynomial version retains M. A proposed common Ward amplitude Z_T therefore has the alternative residual V−(1−Z_T)Q, with every contact fixed.

## Failure and scope

A small independent Gaussian difference between spin smears cannot be discarded inside an unknown raw stress response: pure external Gaussian contractions can multiply that unknown response. Deconvolution or connected insertions removes precisely those terms. The conversion gives no estimate that the remaining potential vanishes, and no nonzero or universal Z_T. The auxiliary diagonal λ remains in a fixed compact interval above 6β; no growing-λ estimate was used.

A general HS/continuous-field derivation was screened and not repeated after finding the prior complete proofs. Only the new real-loop source conversion was developed. Search hits for 2D Ising EMT and Yang–Mills EMT provide no result for the fixed 3D hard-spin Ward problem and were not adopted.

## Evidence and dependencies

The exact [Gaussian check](../check/gaussian_loop_bridge.py) and [output](../check/gaussian_loop_bridge.json) cover 256 spin configurations, 4096 normal-product quadratic contractions, 4096 potential conversions after the justified conditional spin replacement, 15 connected cumulants through four external sources, and 64 matrix entries. The rational spin mixture is a calibration of universal Gaussian algebra, not the actual HS joint state for the chosen rational covariance.

Critical analytic bounds use the already audited full signed-source Gaussian domination on the prescribed original free state. The auxiliary construction was read at commit 3a3508a4335e81173eb42b3517cce6b2e4fddad2, with blobs e6262a97…, 89f12c38…, and 5c8a4255… fixed in the main proof. Standard square completion was also checked in Ostmeyer et al., §2, (5)–(15). No other-unit conditional limit was promoted to a premise.

No old mathematical manuscript, other unit, shared rule, or pending concurrent result was modified. Root handles batch integration and publication separately.

