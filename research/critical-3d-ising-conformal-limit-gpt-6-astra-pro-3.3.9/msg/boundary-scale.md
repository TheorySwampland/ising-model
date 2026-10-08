# Boundary scale branch handoff

Ising 3.3.9, batch 3. Date: 2026-10-09, Asia/Shanghai. Assigned files: [work/boundary-scale.md](../work/boundary-scale.md) and this handoff. No previous file, other unit, shared rule, Git ref, or forum message was modified.

## Result

The original assignment asked whether the maximal plus-boundary budget \(B_A^2/v_A\) could be made small at a fixed source-to-boundary radius ratio. No such upper bound was proved. A different route now supplies the needed free-boundary approximation at that ratio:
\[
0\le\delta_{N,R}:=(V_N-v_{N,R})/V_N
\le C_fN/R,
\]
uniformly for all sufficiently large real source scales \(N\), and integer \(R\ge L_fN\), for the original nonnegative smooth compact probe and unchanged critical nearest-neighbor model.

A finite FK graph coupling and a source-dependent cluster coloring give, after standardization by each source's own variance,
\[
E(X_N-Y_{N,R})^2
\le2(1-\sqrt{v_{N,R}/V_N})\le2\delta_{N,R}.
\]
It follows that
\[
|K_N-K_{N,R}^{\mathrm f}|\le4\sqrt{30\delta_{N,R}},
\qquad
|Ee^{zX_N}-Ee^{zY_{N,R}}|
\le |z|\sqrt{2\delta_{N,R}}e^{(\operatorname{Re}z)^2}.
\]
The corresponding fourth, finite moment and complex transfer is proved in the manuscript. It uses the actual lost variance, not a replacement of the plus-boundary budget by a conditional variance.

A separate size-biased coloring chooses the large-cluster color from a small cluster with probabilities \(a_i/A\). It has the martingale property \(E[M_+\mid M_-]=M_-\) and squared difference exactly \(v_+-v_-\). A second-order Taylor remainder on the imaginary axis and an explicit change of variance normalization sharpen the comparison to
\[
|Ee^{itX_N}-Ee^{itY_{N,R}}|\le t^2\delta_{N,R}.
\]
Thus a negative finite characteristic value with margin greater than \(t^2C_fN/R\) directly gives an actual positive zero below \(t\), and \(K_N\ge12/t^4\). This additional coloring is for one positive scalar source; it does not replace the maximal-envelope coloring in the root's joint extension.

The root then supplied a stop-loss refinement, independently checked by this branch and the magnetic-intake reviewer. For \(U=M_+/\sqrt{v_+}\), \(Z=M_-/\sqrt{v_+}\), \(c(x)=E(U-x)_+-E(Z-x)_+\ge0\), the total mass is \(\delta/2\), and the fourth difference is \(12\int x^2c(x)\,dx\). The Gaussian tail gives \(c(x)\le x^{-1}e^{-x^2/2}\) for \(x>0\). Splitting at \(A^2=2\log(2/\delta)\) proves
\[
|K_+-K_-|\le\min\{2,12\delta[1+\log(2/\delta)]\}.
\]
Thus the physical-ratio fourth-deficit error improves to \(O_f((1+\log L)/L)\). The variance normalization is included explicitly, and no fourth-cumulant coupling monotonicity is used.

## Proof interface

1. On a common finite vertex graph, the smaller free FK configuration is coupled as a subset of the larger by ordered edge heat baths. Partition refinement follows.
2. In each large FK cluster, small-cluster source masses are \(a_i\ge0\). Color all small clusters independently. Give the large cluster the color of the small cluster with largest \(a_i\), using a fixed tie rule. This keeps both Ising marginals correct. Its conditional cross moment is \(A\max a_i\ge\sum a_i^2\), \(A=\sum a_i\). Hence the raw squared coupling error is at most the variance increase.
3. Camia--Jiang--Newman (CJN), equation (58), bounds finite free covariance loss by the sum of correlations to the six reflected images across the cube faces.
4. For an image at distance \(r\ge6n\), MMS on the inner cube \(\Lambda_{\lfloor r/3\rfloor}\), followed by sliding-scale infrared control, gives
\[
G(z)\le C\chi_n/(n^2r).
\]
The original smooth source satisfies \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\), \(W_N\asymp_f N^3\). Summing the six image errors and dividing by \(V_N\) gives \(C_fN/R\).

The finite joint source laws have fixed finite support while the outer free box is exhausted. A subsequential joint limit supplies the original-state coupling. Thus no infinite FK object or uniform outer-volume convergence theorem was assumed. The source scale varies only after this fixed-source passage.

## Primary source

The reflected-image input is:

- Federico Camia, Jianping Jiang, Charles M. Newman, *The effect of free boundary conditions on the Ising model in high dimensions*, [arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814). The unversioned PDF read during this batch has a v2 header dated 12 November 2020. Read scope: the model and Theorem 1 assumptions; full Section 2 current/backbone representation; full Proposition 2; the complete proof through equations (38)--(59).

Although the title and final Theorem 1 conclusion concern high dimension, equation (58) is obtained before using the assumed mean-field two-point asymptotic in equation (59). Every step needed for (58) is valid in \(d=3\).

The root independently read this source and checked the same point. The magnetic-intake branch independently found the same minor event-enlargement issue as described next.

### Event enlargement repair

CJN equation (43) writes an equality between the weight of a pair current with no \(x\)-to-\(y\) path inside the box and the weight of its chosen backbone leaving the box. The implication needed for the proof is only one-sided. Its equation (45) also admits a safe upper inequality after allowing arbitrary compatible continuations following a first boundary hit.

The manuscript avoids both unnecessary equalities: immediately bound by *all backbones hitting the inner vertex boundary*. That larger event has an exact first-hit decomposition. Keep the prefix's consistency and no-prior-original-terminal restrictions. All canceled prefix edges are inside the box. The one-sided deletion reflection then sends the terminal outside the box; recombination gives a subset of all backbones to that reflected terminal. This preserves the final inequality and its constants.

The paired-spin proof of Proposition 2 is also made explicit. The reference \((s,t)\) pair measure has nonnegative monomial moments, and the transformed interaction has nonnegative coefficients. Expanding the finite exponential proves the first correlation positivity needed there. No blanket second GKS claim for constrained \((s,t)\) variables is used.

This proof issue is distinct from the auxiliary cumulant-monotonicity issue around CJN arXiv:2207.12247 that is recorded elsewhere in the repository. The present work uses no cumulant coupling monotonicity.

The two-point scale input is:

- Michael Aizenman, Hugo Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1, equations (5.3)--(5.4), and Theorem 5.6, equation (5.24). The actual statements, \(d>2\) scope, and critical extension were rechecked. This input was already adopted in the first batch; no new power-law exponent or new susceptibility theorem is claimed.

The branch did not rely on an annular lower bound from the source's later prose: its image estimate is derived directly using the correct inner MMS cube.

## Contour consequence

The manuscript also proves an explicit lemma for any variance-one bounded positive-source Lee--Yang law with a positive zero at most \(T\). Let
\[
H=T+2,\quad J=\lceil2H^2\rceil,\quad
d(T)=[6H(J+1)]^{-J}e^{-2H^2/3}.
\]
Among \(J+1\) equally spaced radii in \([T+1,T+2)\), one stays far enough from all zeros up to \(2H\) that
\[
\min_{|z|=S}|F(z)|=|F(iS)|\ge d(T)>0.
\]
There are at most \(J\) relevant positive zeros counted with multiplicity, by \(\sum_jy_j^{-2}=1/2\). A finite radial avoidance argument controls the near factors, and the far product has a uniform logarithmic bound. The finite bounded-source exponential type excludes a Gaussian quadratic prefactor.

Combining this with the new normalized coupling estimate, the sufficient condition
\[
\delta_{N,R}\le d(T)^2/[8H^2e^{2H^2}]
\]
transfers at least one positive zero to the actual source inside radius \(H\), and gives
\[
K_N\ge12/(T+2)^4.
\]
Thus a uniform finite first-zero radius no longer needs an additional independently assumed uniform contour margin. Its radius bound itself is still missing for the growing critical free sources. Independent equal-weight spins show why Lee--Yang geometry alone cannot supply it.

## Review and remaining limitation

Before the manuscript was completed, the root independently derived the finite coloring, normalized \(L^2\) bound, complex comparison and fourth-moment constant. The manuscript was then handed to the magnetic-intake branch for complete written review. The review prompted explicit treatment of boundary endpoints, finite recombination before the free-volume limit, and the distinction between entire order at most one and the numerical exponential type. The shell remark was reduced to a self-contained conditional kernel calculation. The size-biased coloring was added afterward with a separate root review requested. Review changes should be recorded with that review rather than silently broaden the source scope.

No numerical test of a critical amplitude was run. The cluster calculation, moment constant and contour constant have explicit proofs. A future computation can evaluate a finite critical free zero or fourth deficit at the appropriate source-to-box ratio; a guessed numerical \(\beta_c\) is not a certificate.

The initial worst-boundary quantity remains unknown. For a source inside \(\Lambda_{sN}\), domain monotonicity gives \(B_{\Lambda_R}\ge W_N b_{\lceil R+sN\rceil}\), so any uniform fixed-ratio \(B^2/v\) bound would imply the unresolved boundary-to-bulk amplitude. A conditional calculation also shows that any verified unrestricted translation-covariant finite-range positive exit kernel has row mass at least one at criticality: a smaller row mass would force exponential decay by iteration. No unchecked edge coefficient in a particular Simon--Lieb formula is adopted. These checks motivated changing direction to returning-backbone reflection and free FK coloring.

The root is developing a separate common-envelope extension for signed probes, joint moments and field topology. This branch's theorem and coupling are for one nonnegative compact smooth probe. Its concrete remaining non-Gaussian input is a finite free nonlinear response, normalized fourth deficit, or bounded normalized zero radius on the same boxes. No such positive uniform input is claimed here.
