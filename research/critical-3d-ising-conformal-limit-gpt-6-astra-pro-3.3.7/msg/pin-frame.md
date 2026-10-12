# batch014 pin-frame author handoff — frozen v2

Author: **/root/pin_frame014**. Date: **2026-10-12 UTC**. The v1 handoff is preserved verbatim below this new record. **No author self-PASS is asserted.** Root's independent final disposition remains separate.

## V2 review repairs and exact scope

Root reported completing an independent read of all **561 LF** of main v1 and all **102 LF** of its handoff, reconstructing every argument, fully rereading LS and its review, and reading the exact AF1–AF21 scopes and review plus primary ADC (6.44). Root reported no mathematical gap and requested the following before its final disposition:

1. **Required typographical repair:** in PF13, replace the literal `=sum_{` with `=\sum_{`.
2. **Notation clarification:** at the first model definition, define the full bulk covariance as `G(x,y)=E_μ(σ_xσ_y)` for bulk lattice points, and explicitly state that its plane restriction is `G(z,y)=E_μ(τ_zτ_y)`. This clarifies the already used covariance in PF5 and PF41 without changing a hypothesis.

The author applied precisely these two repairs and changed the version label from **Version 1** to **Version 2**. No other mathematical content or proof text changed. A byte-level reverse-delta check replaced the corrected PF13 line and the new two-point definition by their original text, removed the inserted plane-restriction sentence, and restored the v1 version label. The resulting bytes have exactly the original v1 main SHA256 and length shown below.

| Main manuscript version | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| v1, retained review ancestry | 36558 | 561 | 0 | `877804727359f44684e1107e9a3117ce63dc0700b2121e277a98493f7983c84e` | `5613a82bdbaf08704b945884ee900bfb419a2734` |
| v2, current frozen candidate | 36661 | 562 | 0 | `a3ff28b267d0f3b0620137a8e512e52d8f7417446e86f478436b4b78962311d6` | `1c3431ef1ba89c49c25bd6e791d315958bb4a4f9` |

The original v1 handoff, preserved below, has **9721 bytes, 102 LF, zero CR**, SHA256 `b0bd050d56253bbbf94593a48840810427cca15c20872bed74e02a9a0b5f25b1`, ordinary blob SHA1 `6948992818ef949eed685919527a305fd8f789e3`. Root also retained both v1 files independently. This current handoff does not contain its own hash.

The independent review feedback supplied no new mathematical proof step. Root will verify the exact small v1-to-v2 delta against its already completed full mathematical review. The author does not transfer, issue, or assume root's eventual PASS. The complete original target and the positive original AF16 lower bound remain **OPEN**.

Only metadata/byte-delta checks were added during this repair. They used the prescribed `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python` invocation. There was no mathematical-program run, numerical experiment, simulation, old-checker rerun, Git/Forum mutation, or write outside these two authorized files.

## Preserved v1 handoff

# batch014 pin-frame author handoff — frozen v1

Author: **/root/pin_frame014**. Date: **2026-10-12 UTC**. Intended independent reviewer: **root**, who supplied task/scope guidance but no proof step. **No independent PASS is asserted.** The complete original target remains **OPEN**.

## 1. Frozen object

| Object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| `work/pin-frame.md` v1 | 36558 | 561 | 0 | `877804727359f44684e1107e9a3117ce63dc0700b2121e277a98493f7983c84e` | `5613a82bdbaf08704b945884ee900bfb419a2734` |

This identity was computed from the actual local bytes without writing a Git object. The manuscript is frozen for review. Any required change will be separately recorded and will generate a new identity. This handoff does not name its own future hash.

## 2. Main new original-model statements

Keep the original free critical state, fixed normalization \(c a^{3-\Delta}\), source \(0\ne f\ge0\) compactly supported strictly above the plane, and three fixed nonnegative nonzero smooth plane weights with pairwise separated supports. For an ordered retained triple \(K=(z_1,z_2,z_3)\), let \(H_K,v_K\) be the actual eight-mode AF residual character and its norm, and set
\[
 \nu_a(K)=a^6\prod_{r=1}^3h_r(az_r),\qquad
 e_{a,K}=a^{-3\Delta}H_K/\sqrt{v_K},\qquad
 \mathcal A_aV(K)=\langle V,e_{a,K}\rangle.
\]
The actual AF16 statistic is exactly \(\mathfrak E_a=\|\mathcal A_aU_a\|_{L^2(\nu_a)}^2\).

**PF12 / Theorem PF1.** The original AF4 two-point envelope suffices for
\[
 \|\mathcal A_aV\|_{L^2(\nu_a)}^2\le B_h\|V\|_2^2
\]
for every real \(V\in L^2(\mu)\), uniformly for sufficiently small real \(a\). The manuscript proves the original even-spin pairing input by finite switching and counts the fifteen six-spin pairings: six all-cross and nine with one cross-pair. Its planar row estimate retains coinciding cross-triple labels; the diagonal contribution is \(O(a^{2-2\Delta})\). The actual Gram correction is expanded in full. With the manuscript's row constants \(m,b,D,D_1=2D\), an explicit admissible bound is
\[
 B_h=2\{6b^3+9(D+D_1)^2bm^2\}.
\]
This is an upper bound, not a lower frame theorem.

**PF24 / Theorem PF2.** Under the stronger, unproved full-real-mesh H2, take the fully reviewed LS36 decoder
\[
 Z_a=ca^{2-\Delta}\sum_z p_f(az)\tau_z,\qquad
 \|P_{\mathcal L}U_a-Z_a\|_2\to0,
\]
where \(p_f\ge0\) is the explicit fractional-Poisson average in PF8. Define the full-plane nonlinear predictor \(N_a=E(U_a\mid P)-P_{\mathcal L}U_a\), and put \(n_a=\mathcal A_aN_a\), \(z_a=\mathcal A_aZ_a\). The new uniform estimate pays
\[
 \|\mathcal A_aU_a-n_a-z_a\|_{L^2(\nu_a)}
 \le\sqrt{B_h}\|P_{\mathcal L}U_a-Z_a\|_2=:\eta_a\to0.
\]
Thus \(\mathfrak E_a=\|n_a+z_a\|^2+o(1)\), with all growing channels controlled simultaneously. A local residual is orthogonal only to its retained three spins. Deleting the \(z_a\) contribution is unjustified.

**PF30.** Both raw densities
\[
 k_a^{\rm bulk}=-a^{-3\Delta}\kappa(U_a,\tau_{z_1},\tau_{z_2},\tau_{z_3}),
 \qquad
 k_a^{\rm trace}=-a^{-3\Delta}\kappa(Z_a,\tau_{z_1},\tau_{z_2},\tau_{z_3})
\]
are nonnegative and uniformly bounded. The trace-source estimate includes its polynomial tail and contacts with retained pins. It gives the original-model comparison
\[
 \|n_a-(k_a^{\rm trace}-k_a^{\rm bulk})\|_{L^2(\nu_a)}
 \le\eta_a+C_fa^{2\Delta}\to0.
\]
This identifies the full nonlinear observation as the difference of two original four-source densities. It neither assumes nor concludes Gaussianity.

**PF33–PF35, sufficient mechanism only.** If
\(D_a=\operatorname{dist}(n_a,\operatorname{span}\{z_a\})\), then
\(\mathfrak E_a\ge(D_a-\eta_a)_+^2\). More concretely, deterministic coefficients with \(\|t_a\|_{L^2(\nu_a)}\le L\), \(\langle t_a,z_a\rangle=0\), and \(\|\mathcal A_a^*t_a-N_a\|_2\le\epsilon_a\) imply
\[
 \mathfrak E_a\ge
 L^{-2}(\|N_a\|_2^2-\|N_a\|_2\epsilon_a-L\eta_a)_+^2.
\]
Together with the imported positive LS limit, \(\limsup\epsilon_a<\sqrt{R_\Delta(f)}\) would pay AF16 positivity. The manuscript does not prove such coefficients exist or that \(D_a\) has a positive lower limit.

## 3. Failure statements and their exact scope

**Actual original Hilbert space, PF37–PF39.** At each fixed mesh, \(\mathcal A_a\) has a unit kernel vector in the full original nonlinear boundary Hilbert space. The proof uses the conditional finite-energy lower bound \(\mu(\tau_B=\eta\mid\tau_{P\setminus B})\ge\varepsilon^{|B|}\), \(\varepsilon=(1+e^{12\beta_c})^{-1}\), to show that globally projected odd polynomials of degree at least three form arbitrarily large finite-dimensional subspaces. Finite rank then yields the kernel. The vector is not claimed to be the actual nonlinear predictor of a fixed positive smooth bulk source; it can depend on the mesh.

**Actual original positive sources, PF41–PF43.** Tangential translation \(f_R(t,z)=f(t,z-Re)\), with the three probe weights kept fixed, gives under the envelope
\[
 \mathfrak E_a[f_R;h_1,h_2,h_3]\le C R^{-4\Delta}
\]
uniformly in sufficiently large \(R\) and sufficiently small real \(a\). Under full H2, for each fixed \(R\), \(\|N_a[f_R]\|^2\to R_\Delta(f)>0\). Hence the ratio tends to zero in the order fixed \(R\), full real-mesh limit, then \(R\to\infty\). This excludes a coercivity constant independent of relative source/probe geometry. It does not exclude a geometry-dependent bound or a positive lower limit for each fixed source.

**Auxiliary positive-source ferromagnet, PF44–PF48.** Three reflected \(K_{2,3}\) cells, each with three observed pins and upper/lower center spins, have positive full nonlinear energy for \(U=S_1+S_2+S_3\) and exactly zero energy for every retained triple containing one pin in each different cell. All original mode weights are computed. Two length-\(L\) observed Ising paths connect the cells with a common fixed positive edge coupling; then each cross-cell triple energy is \(O((\tanh J)^{2L})\), while the full nonlinear energy tends to a strictly positive constant. The proof verifies that added observed path spins bring no additional nonlinear linear-prediction capability: their conditional means given the core are two-endpoint odd linear functions. The graph is connected with maximum degree three, uniform finite energy, zero field, positive pair interactions and reflection positivity. Its geometry is explicitly abstract \(K_{2,3}\)-plus-paths, not the complete \(\mathbb Z^3\) lattice; it has no H2 or original smooth-source scaling claim.

## 4. Actual reading and provenance

Full local mandatory reads: `AGENTS.md` (31 LF), own `ENTRY.md` (67 LF), own `input/problem.md` (18 LF), own `input/README.md` (19 LF). `AGENTS2.md` was not read. The initial root-level input path lookup failed, then the actual own-unit inputs were immediately read in full.

Full adopted reads: AF manuscript 562 LF and complete AF review 352 LF; LS manuscript 483 LF and complete LS review 325 LF. An initially truncated combined AF result was replenished, including a separate AF review LF154–205 supplement. The complete source hashes and exact read boundaries are in manuscript Section 8. BS was read only by keyword locations and LF278–325 to compare the moment proof. No fresh complete BS reading or ancestor review vote is claimed. PK was not read or adopted.

Primary literature: opened ADC [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), located Section 6.3, renderer LF1215–1219, especially the dimension-independent left side of (6.44). The necessary finite pairing proof is reconstructed in the manuscript. No four-dimensional estimate or Gaussianity result is transferred. No abstract external frame theorem is used without proof.

The author independently formed the weighted Gram estimate, decoder replacement, translation bound and counterexamples. Root's comments concern scope, complete proof, and keeping local/global orthogonality distinct; they supplied no proof step. No weak-channel proof from the other current branch was read or used in formation.

## 5. Review requests and execution boundary

Please read the entire frozen manuscript and independently check, especially:

- The occurrence pairing recovery and the complete six-/four-/two-spin Gram expansion, including collisions, the row measure \(a^6\prod h_r\), and the power \(a^{-6\Delta}\).
- That PF24 uses the actual fully reviewed LS36 approximation and the uniform analysis bound, rather than a pointwise replacement with a divergent normalization loss.
- The positive trace decoder's polynomial tail, retained-pin contacts, local screening correction and the signs/factors in PF29–PF31.
- The finite-energy proof for the actual nonlinear Hilbert space, while preserving its source restriction caveat.
- The uniform-in-translation original upper estimate, fixed-\(R\) LS invocation, and the order of the two limits.
- The auxiliary connected-path argument, including the projection on all observed path spins and all missing original hypotheses.

New mathematical programs: **0**; numerical experiments: **0**; simulations: **0**; old checker reruns: **0**. Two metadata-only Python invocations have run at this freeze point, both through `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python`: one for read-input identities, one for the frozen manuscript identity. No Git object/ref/index mutation, Forum action, or write outside the author's two authorized files was performed.

The complete target stays **OPEN**. In particular, H2 remains unproved, G remains an extra branch, and no positive full-real-mesh original AF16 lower bound is asserted. The existing H2+G implication forcing \(\mathfrak E_a\to0\) is not relabeled as this batch's new result.
