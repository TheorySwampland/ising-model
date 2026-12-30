# Independent endpoint bridge review

Research date: 2026-10-09. Reviewer: energy_bridge, acting on the root's explicit review assignment after authoring the separate energy-reconstruction boundary note. The reviewer did not participate in developing the endpoint argument, its ordered-box volume gain, the actual-level refinement, or the axial sequence.

Reviewed manuscript: [endpoint-bridge.md](../work/endpoint-bridge.md), including (E1)–(E16), the full proof, original law and normalization, actual-level refinement, and axial obstruction. The frozen main proof [pair-critical-bridge-floor.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/pair-critical-bridge-floor.md) was read completely. The exact charged-leg inequality (14) and its local norm/normalization derivation were checked in the frozen [parity-charged-leg-response.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-charged-leg-response.md). The edge-cavity and switching derivation of the current normalization was checked in the frozen [pair-current-bridge-response.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/pair-current-bridge-response.md).

The reviewed manuscript snapshot has SHA256 7fb56613b0cbdea954f6db98527bed8933b91f23092054b03c1088c6a5f3458d. Subsequent changes limited to review status or links do not alter the checked equations; any mathematical change needs a scoped follow-up.

## Verdict

**Pass.** The new volume gain is valid with the original full critical lattice, four independently summed smooth sources, and unchanged collar. The refinement using the actual correlation level is valid. The lacunary axial example rigorously rules out the claimed stronger relative-decrement implication from the listed axial premises alone.

The substantive conclusions are

\[
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-6},
\qquad
\delta_R(0;W_R)\ge cR^{-23},
\]

and the actual-level estimate

\[
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^4h_R^5.
\]

No finite-box critical lower bound, source-law replacement, unproved off-axis spectral positivity, or source-normalization adjustment is needed. None of these estimates proves a nonzero limiting fourth amplitude.

## Local extension

The frozen single-edge proof uses the following facts about a probe \(e=(u,u+e_i)\):

* Its midpoint plane has the first source \(a\) on the \(u\) side and the second source \(b\) on the other side.
* All relevant normal and transverse coordinate differences are bounded by a deterministic multiple of \(R\).
* Each coordinate distance of \(v=u+e_i\) from \(b\) is no larger than the corresponding distance of \(a\) from \(b\).

Every edge with both endpoints in the coordinate-ordered box \([a,b]\) has these properties. Membership in the frozen three-segment path is not used by its off-axis estimate (16); that path was a later device for finding and counting admissible edges. Thus the extension in (E7) is justified.

The determinant estimate is used with its actual \(G(a,b)\) denominator. Its decomposition has two nonnegative terms, and the first is at least

\[
G(b,v)\,[G(a,u)-G(a,v)]
\ge G(a,b)\,[G(a,u)-G(a,v)].
\]

The second inequality is coordinatewise correlation monotonicity, which the frozen reflection theorem derives from its multiplicative reflected difference. It holds off axis and does not require convexity of an off-axis correlation sequence. The denominator therefore cancels, giving (E8) with no extra power of \(R\). The unchanged collar stays a positive macroscopic distance from every source, so \(a,b,u,v\) are distinct at all sufficiently large scales.

## Source mass and common orientation

The positive sets of the two nonzero nonnegative smooth profiles are nonempty and open. For any selected \(a_0\) in the first, the second positive set cannot be contained in three coordinate hyperplanes through \(a_0\). A point \(b_0\) with all three nonzero coordinate differences exists. Small closed axis-aligned cubes inside those positive sets give the uniform coordinate gap and fixed signs in (E9).

One fixed coordinate reversal makes the two cubes ordered. The reversal is an exact lattice symmetry; it transports the original \(P\), collar, and source functions. It does not impose a different physical graph or choose a new collar. Compactly supported Riemann sums give both limits in (E10), and their positive lower limits provide a uniform positive original pair mass. This use of a positive-mass subset is legitimate because all omitted responses are nonnegative.

## Collar volume and depth

This is the principal new step. For any pair in the two chosen source cubes, let \(q=a+t_*(b-a)\) be any boundary intersection of the straight segment with \(R\partial P\). Such an intersection exists because the first source is inside \(RP\) and the second is outside it. A finite closed cubical union can be nonconvex; the argument only uses that inside/outside separation.

Both source-to-boundary distances are at least \(10\eta R\). If the uniform upper bound for \(\|b-a\|_\infty/R\) is \(L\), then

\[
t_*\ge10\eta/L,\qquad
1-t_*\ge10\eta/L.
\]

Each coordinate difference is at least \(\varepsilon R\). Hence \(q\) has distance at least \(\gamma R=10\varepsilon\eta R/L\) from each of the six faces of the ordered box. The cube of half-side \(rR\), with \(r<\min(\eta,\gamma/4)\), is therefore fully contained in the ordered box and in the original boundary collar in the required midpoint sense.

Take initial lattice vertices in a slightly smaller concentric cube and one fixed positive coordinate direction. Their number is at least a positive constant times \(R^3\), independently of the location of the possibly nonlattice center \(q\). For sufficiently large \(R\), their terminal vertices are still in the larger cube. Each normal depth is at least a positive constant times \(R\), because the whole larger cube has that margin from the corresponding source-box face. There is no multiple counting: this is a set of distinct physical edges in one orientation.

Thus each selected pair has

\[
L_R(a,b)\ge
cR^3\cdot R\cdot R^{-10}=cR^{-6}.
\]

The crossing point and cube may depend on the pair because the bound concerns the full original window sum separately for that pair. Uniform constants and the positive original pair mass then justify the average. No law conditioned on a selected pair has replaced the original source sums.

## Current and fourth-deficit normalization

The frozen one-edge current identity is

\[
\partial_{J_e}\log G_J(a,b)
=\frac{1-t_e^2}{t_e}\,
\mathbb P_J^{ab,\varnothing}(\mathcal B_e(a,b)).
\]

Its derivation retains the \(\cosh J_e\) sum of arbitrary even vacuum multiplicities on the pivotal physical support edge. It concerns a sourced current and an independent vacuum current, with their full original normalizers. At the critical homogeneous endpoint, multiplication by \(a_c=t_c/(1-t_c^2)\), summation, and the original independent source average give exactly (E5). The note treats the actual infinite-current passage as a credited theorem, not as a new construction.

The frozen charged-leg inequality applies to exactly the same \(\Lambda_{R,e}\) and collar:

\[
\delta_R(0;W_R)
\ge cR^{-8}\sum_e\Lambda_{R,e}^2
\ge cR^{-11}\left(\sum_e\Lambda_{R,e}\right)^2.
\]

The \(R^{-11}\) already contains the full \(O(R^3)\) window count. Inserting the new \(R^{-6}\) floor therefore gives \(R^{-23}\), as stated. The exponent is not \(R^{-22}\) or \(R^{-24}\), and no second source-mass factor is missing. Multiplying all physical source observables by a fixed common normalization has no effect on these logarithmic response identities.

The manuscript correctly distinguishes this result from an absolute lower bound for the scaled fourth moment.

## Actual correlation level

Read \(B_0\) in (E13) as a fixed geometric bound large enough to cover the normal and transverse *relative* source-to-probe coordinates in the local reflection construction. Such a choice exists because all source and retained-edge coordinates lie in a fixed bounded macroscopic region. Merely bounding an absolute coordinate and then using the same number for its difference would be insufficient without increasing that fixed constant; the manuscript permits it to be chosen large enough.

Every transverse correlation used by the middle reflection factor is at least the minimum \(h_R\), and the chosen axial correlation \(g_D\) is also at least \(h_R\). The critical envelopes give

\[
cR^{-2}\le h_R\le g_D\le CR^{-1}.
\]

Since \(h_R\le g_D\le C_0/(2M_0)\), the candidate depth of order \(C_0/h_R\) is beyond \(M_0\) and satisfies the required stopping condition. Minimality gives \(g_{2M-1}\ge h_R/2\), including the \(M=M_0\) case. All axial indices needed for the two normal increments lie between 1 and \(2M-1\). The frozen \(d_m\ge cg_m^2\) bound therefore supplies \(h_R^2\) for each normal decrement, while the transverse reflected factor supplies \(h_R\).

The same two applications of the reflected multiplication inequality give

\[
G(a,u)-G(a,v)\ge c(n_e+1)h_R^5.
\]

The already verified collar volume and depth count then produce \(R^4h_R^5\). This proves (E14). It uses the actual homogeneous two-point function, not a guessed critical exponent or an off-axis spectral representation.

## Axial calibration

The stated measure in (E15) is positive and has total mass one:

\[
\int_0^1(-\log\lambda)\,d\lambda=1,\qquad
Z=1+\sum_kM_k^{-1}.
\]

Its moment formula is exact because \(\int_0^1\lambda^n(-\log\lambda)\,d\lambda=(n+1)^{-2}\). It implies complete monotonicity, all Hankel reflection inequalities, and \(g_{n+m}\ge g_ng_m\) by covariance positivity for increasing powers of one scalar variable. No atom lies at 1.

For the envelope, the lower bound is the continuous part. On \(M_k\le n\), the atom mass is at most \(M_k/n^2\), and the lacunary sum of those \(M_k\) is at most \(2n\). The remaining reciprocal sum is at most \(2/n\). Thus the stated inverse-distance upper envelope is uniform. The argument does not rely on a fitted asymptotic exponent.

With \(M=M_k\) and \(n=M^{2/3}\), the previous largest atom has scale \(M^{1/3}\), so every earlier atom is exponentially suppressed in \(M^{1/3}\). Future atom masses are \(O(M^{-3})\), the continuous contribution to \(g_n\) is \(O(M^{-4/3})\), and the current atom is \(M^{-1}(1+o(1))\). For the decrement, the continuous part is \(2M^{-2}(1+o(1))\), the current atom is \(M^{-2}(1+o(1))\), and the other contributions are \(o(M^{-2})\). The constants in (E16) follow:

\[
g_n\sim (ZM)^{-1},\qquad
d_n\sim3(ZM^2)^{-1},\qquad
d_n/g_n^2\to3Z,\qquad
nd_n/g_n\to0.
\]

This refutes any uniform implication \(d_n\ge cg_n/n\) from exactly the stated axial assumptions. It also demonstrates why a fixed multiple of \(n\) need not halve this sequence's current level. The manuscript correctly declines to extend this artificial sequence to a spatial Ising propagator. It is not a counterexample to the original model or its full spatial reflection inequality.

## Remaining scope and review method

All new geometric estimates are made after fixed-label free exhaustion into the actual homogeneous critical state. The auxiliary depth may grow with \(R\), but at each scale it is selected only after the infinite-volume inequalities are available. No uniform lower bound in a finite free box is inserted.

The credited critical envelopes, the frozen physical-current limit, and the literature's separate scale-integrated theorem remain imported at their stated scopes. This review did not redo all historical proofs or count existing author/reviewer labels as new evidence. It reconstructed the new extension, volume count, normalization, actual-level variant, and lacunary counterexample directly. No numerical test was needed for these elementary geometric and asymptotic steps, and no manuscript or other unit was modified by the reviewer.

The proof has exhausted the available \(O(R^3)\) collar-volume gain within this particular estimate. A further improvement must strengthen a local reflected response, the charged-leg comparison, or the separate bridge from relative response to the physical fourth amplitude.

