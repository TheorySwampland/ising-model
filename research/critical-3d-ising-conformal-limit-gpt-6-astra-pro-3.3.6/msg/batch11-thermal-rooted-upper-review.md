# Complete independent review of the B11 all-root upper and its obstruction

Unit: Ising 3.3.6. Reviewer: linear-source contributor. Date: 2026-10-09, Asia/Shanghai.

**Verdict: PASS for RU1–RU25 and their full stated scopes.** No mathematical correction is requested. One definition clarification concerning source-free components was sent to the developer and is recorded below.

Reviewed manuscript: [batch11-thermal-rooted-upper-attempt.md](../work/batch11-thermal-rooted-upper-attempt.md).

Complete mathematical freeze read and checked: `2418655670e32545188839e91aeeaa62483851227b1473bb2d531ffc21263161`.

## Independence and method

The reviewer did not develop the all-root upper, choose the source-edge example, compute its root values or construct the comb. The full manuscript was read together with the preceding forest/bridge manuscript and the necessary already reviewed DL/TD identities. Every source subtraction and all six root values were independently reconstructed from the actual finite tree spin law. No author test, numerical scan or reported status was used as proof evidence.

The reviewer's separate LF source-budget development independently used elementary tree four-point correlations. That shared mathematical background is disclosed; it did not supply RU's inserted pair, minimization, diagonal deletion, source normalization or dimension-dependent example. The present review concerns those complete new claims, not a second review of LF.

## 1. The all-root inequality and its exact order, RU1–RU6

At zero field, expanding the six-spin moment into cumulants gives

\[
G_6=U_6+\sum_{\text{15 position pairs}}G_2U_4
+\sum_{\text{15 pair partitions}}G_2G_2G_2.
\]

The first-root inequality for a fixed root has five terms `G_root,j G_4(rest)`. On expanding each four-spin moment, its pair partitions produce each of the 15 six-position pair partitions exactly once. Those cancel the final sum above. The only surviving terms are the ten pair choices not containing the root, with `−U_4 = V_4`, proving `U_6 ≤ B_r`. Repeated physical labels do not alter the formal pair counts. Taking the minimum separately on each fixed six-position list is valid.

Independent normalized differentiation of `U_4(J)` by `σ_x σ_y` gives

\[
\partial_{xy}U_4(J)
=U_6(x,y,J)+\sum_{a\in J}
\left[G_{xa}U_4(y,J\setminus a)+G_{ya}U_4(x,J\setminus a)\right].
\]

For example, in a direct six-moment expansion the source-source pair term and six observer-observer pair terms cancel the normalization and differentiated pair products. Each of the remaining 12 three-pair products is counted twice by the eight displayed source-observer terms, giving exactly the stated coefficient one for each orientation. This reconstructs RU3–RU4 without dropping a `G_xy U_4` term or adding an incorrect source factor.

The source diagonal `w_x² σ_x²` is constant and is deleted before this upper bound is applied. The minimum is taken before the source sum. The positive part is taken after the signed, correctly weighted sum with coefficients `2 w_x w_y / C`. Therefore the monotonicity of the positive-part function gives RU6 for exactly the candidate defined in RU5. None of the three operations is interchanged with another.

## 2. Physical component tensorization, RU7–RU8

A nonzero fourth cumulant requires all four of its arguments to be in one independent component. A nonzero two-point factor requires its two arguments to be in one component. Consequently, if the six arguments are not all in one component, the only possible nonzero products in any root sum have a `4+2` split. Choosing the root from the two-position component excludes its only potentially nonzero two-point pair; the corresponding root upper is zero. Other component count patterns have no nonzero summands in the first place. This proves RU7 with formal repeated arguments included.

If the observations occupy several components, every all-root term is zero and every subtracted `H` term is nonnegative, so the positive part vanishes. If all observations are in a component b, a source pair with any source position outside b has zero all-root term and zero `H`. The remaining expression is that of the single component, multiplied by `C_b/C`. Thus its squared norm adds with weights `(C_b/C)²`, exactly as RU8 states.

The natural convention is `C_b = E X_b²`, and a component with `C_b = 0` has no source, no response and contributes zero. Equivalently the sum may be restricted to `C_b > 0`. The reviewer requested that this harmless convention be stated explicitly, to avoid writing zero times an undefined component normalization. This changes no identity or estimate.

## 3. Actual source, observation law and matrix normalization

The model is a connected tree with source edge `op`, spoke edges `oa_r` and observed dimer edges `a_r b_r`, with parameters `ρ, ε, t` all strictly between zero and one. The source is `X = σ_o + σ_p`, so `X² = 2 + 2 σ_o σ_p` is nonconstant.

Summing the unobserved leaf spin p gives the constant `2 cosh J_op` independently of all other spins. Thus every observer moment is independent of the source-edge coupling, at every finite value, and its normalized source derivative vanishes identically. This checks RU10 directly, without relying only on a sign theorem.

The independent edge representation gives `C = 2(1+ρ)`, `F_a = (1+ρ) ε`, and `F_b = (1+ρ) ε t`, so `s_a = k ε²`, `s_b = k ε² t²`, with `k = (1+ρ)/2`. The observer correlations in RU12 then follow along their unique paths.

The exact squared-correlation a-row sum is

\[
1+t^2+(N-1)\epsilon^4(1+t^2).
\]

The corresponding b-row sum replaces the cross-dimer factor by `ε⁴(t²+t⁴)` and is no larger. The squared-correlation matrix is a genuine covariance matrix of the overlap variables, hence positive semidefinite. The nonnegative row-sum bound therefore proves admissibility of RU13 without assuming entrywise order implies Loewner order. Summing the two source-response squares per dimer gives precisely RU14.

## 4. Independent enumeration of all six root values

Fix two different dimers and `J = (a_r,b_r,a_s,b_s)`. The four-spin moment is `t²`, and the negative fourth cumulant is `2 ε⁴ t²`. With one repeated root o,

\[
V_4(o,o,i,j)=2G_{oi}G_{oj}.
\]

The four distinct correlations with one o have values `2 ε³ t²` when an a-position is omitted and `2 ε³ t` when a b-position is omitted. Multiplication by the corresponding `G_oj` therefore gives the same `2 ε⁴ t²` for all four choices of j. This reconstructs RU15–RU17 from the four-point definition.

Replacing the unique p by o contributes exactly one factor ρ to every moment block containing p. A product in a cumulant partition or a term of a root sum contains that unique p in exactly one factor, so the same factor applies to the complete cumulant and to each root value. Thus it is legitimate to compute on the auxiliary formal list `(o,o,J)` and then multiply by ρ. The original six positions `(o,p,J)` are all physically distinct.

For a source-position root of `(o,o,J)`, the ten allowed position pairs split into:

* Two within-dimer observer pairs, each contributing `2 ε² t²`.
* Four cross-dimer observer pairs, each contributing `2 ε⁴ t²`.
* Four source-observer pairs, each contributing `2 ε⁴ t²`.

This gives `B_source = 4 ε² t² + 16 ε⁴ t²`, for each of the two source roots.

For any observer-position root, the ten pairs split into:

* The source-source pair, contributing `2 ε⁴ t²`.
* Six source-observer pairs, together contributing `12 ε⁴ t²`.
* The remaining within-dimer observer pair, contributing `2 ε² t²`.
* Two cross-dimer pairs, together contributing `4 ε⁴ t²`.

This gives `B_observer = 2 ε² t² + 18 ε⁴ t²` for each of the four observer roots. It is strictly smaller than the source-root value because the difference is `2 ε² t²(1−ε²) > 0`.

The exact derivative subtraction has eight terms: for each of the four j, two orientations each give `ρ G_oj V_4(o,J\setminus j) = 2ρ ε⁴ t²`. Hence `H_op,J = 16ρ ε⁴ t²`. Subtracting it from the minimum root value yields

\[
B_*(o,p,J)-H_{op,J}
=2\rho\epsilon^2t^2(1+\epsilon^2),
\]

as in RU20. Multiplying by the unique off-diagonal source coefficient `2/C` and by `u⁴ G_J` gives exactly RU21. No source diagonal is left to create this positive upper, and the true response is still zero.

## 5. Norm growth and explicit constant, RU22–RU23

There are `24 binom(N,2) = 12 N(N−1)` distinct ordered tuples of the tested form. Squaring RU21, summing only those tuples and dividing by RU14 gives the coefficient

\[
\frac{192\rho^2}{(1+\rho)^4}
\frac{u^6t^8}{1+t^4}(N-1)(1+\epsilon^2)^2.
\]

At `ρ = t = 1/2` it reduces to `(16/459) u⁶ (N−1)(1+ε²)²`. The choice `ε = N^(−1/4)` gives `u² = 1/[(5/4)(2−1/N)] ≥ 2/5` and `A = (153/256)u²`, uniformly positive and finite. Using `u⁶ ≥ 8/125` and `(1+ε²)² ≥ 1` yields `128(N−1)/57375`. This independently checks the stated constant and the source normalization.

All couplings remain finite and positive for every finite `N ≥ 2`. The lower bound diverges while the actual positive response norm is identically zero. It refutes the proposed budget for this specific repaired upper, not a budget for the actual thermal response.

## 6. Finite induced cubic comb, RU24–RU25

The listed vertex set has exactly the claimed nearest-neighbor edges. Adjacent arms are separated by two units in the horizontal coordinate; no a-vertex is adjacent to a different backbone vertex, and no b-vertex is adjacent to the backbone or to another arm. The graph is a connected tree of maximum degree three and is induced in the cubic lattice.

At finite backbone coupling K, each observer cross-correlation is its star value times a power of `tanh K`, and each within-dimer correlation remains t. The fixed star-based u therefore remains admissible by the same nonnegative row-sum bound. Source responses are positive for finite positive K, and their budget tends to the positive star budget.

For fixed N the finite moment formulas converge as `K → ∞` to the star moments, since all backbone spins identify. Fourth and sixth cumulants, each root upper, the finite minimum, the exact subtraction, the positive part and the resulting ratio are continuous in these finitely many moments once the positive limiting denominator is fixed. Therefore a finite `K_N` attains at least half the positive lower bound already established. This proves the existential finite choice in RU25; no infinite coupling is used in the counterexample family itself.

The unobserved source leaf p remains attached only to o for every finite `K_N`, so the true observer law is exactly independent of the source-edge coupling throughout, not merely in the contraction limit. The resulting examples have nonuniform positive couplings on finite induced cubic subgraphs. They are not the unmodified full unit-coupling critical cubic model.

## Review conclusion and binding

The complete all-root construction, physical component reduction and connected obstruction pass. The decisive normalization cancellation is demonstrated exactly, while the claimed failure is confined to the proposed intermediate upper. The manuscript retains the unresolved actual positive-response budget and the original continuum target.

The only requested edit is the source-free-component convention recorded above. The mathematical freeze remains the complete original SHA256 given at the start; any clarified or metadata-only canonical version should be bound separately after its diff is checked.

### Clarified canonical binding

The developer added exactly one paragraph at the start of Section 2, defining `X_b`, `C_b = E X_b²`, `p_b = C_b/C`, and the zero response convention when `C_b = 0`. The reviewer read that paragraph and checked the complete byte-level change: removing this one paragraph from the clarified file reproduces SHA256 `2418655670e32545188839e91aeeaa62483851227b1473bb2d531ffc21263161` exactly. There were no other changes.

The clarified canonical manuscript is SHA256 `47902575b97aae670731f1ccb5aa64db58e30d6e90ab50c81bd49f3a694b7aa3`. The complete PASS above applies to it. This binding check resolves the sole definition clarification; it is not another independent mathematical review or an additional vote.
