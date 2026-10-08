# Review of the functional vector moderate-deviation principle

Review date: 2026-10-08. The complete current [moderate-deviation note](../work/vector-moderate-deviation.md), including the source-pair consequence (18)–(20), was checked against the precise logarithmic and exponential bounds in [finite-bundle-response.md](../work/finite-bundle-response.md) and the actual vector normalization, covariance estimate, Hilbert convention, and Gibbs-tilt interface in [vector-joint-contact.md](../work/vector-joint-contact.md). Those previously audited proofs were not rerun. A separate targeted calculation independently checked the all-mode estimate and exponential tightness (7)–(12).

**Verdict: equations (1)–(20) and the stated full functional principle pass.** No mathematical correction is required. The speed condition, good rate function, actual source shift, and complete-law discrimination exponent have the stated normalization. The argument controls the infinite-dimensional tail at exponential speed and does not infer a functional principle from finite-coordinate limits alone. The inline-math formatting and squared-tail wording corrections made during review are present in the inspected final file.

## Growing source and speed

For the fixed baseline normalization \(b=\sinh(2\beta_c)/(2q_0)\), the score array is exactly

\[
d_a(k,\cdot)=b\epsilon_a(f_x(ak),f_x(ak),f_y(ak),-f_y(ak)),
\qquad \epsilon_a=\sqrt{av_a}.
\]

Both vector components are centered at the baseline state, so this is the centered bundle score without an omitted linear term. Sampling gives \(R_a^2=O_f(v_a)\) and \(\|d_a\|_\infty=O_f(\epsilon_a)\). Splitting the row kernel at distance \(a^{-1}\) gives weighted potential \(O_f(\epsilon_a\log(e/a))\). Consequently every fixed real source multiplier eventually belongs to the interval in the bundle logarithmic estimate. Its cubic remainder divided by \(v_a\) is \(O_f(\epsilon_a)\), even though \(R_a\) is unbounded.

The score variance is \(v_a\operatorname{Var}\mathsf Z_a(f)\). The existing contact estimate has error \(O_f(a)\) after division by \(v_a\), proving

\[
\Lambda_a(f)=\frac\chi2\|f\|_2^2+O_f(a+\epsilon_a).
\]

The condition \(\epsilon_a\log(e/a)\to0\) implies \(\epsilon_a\to0\) and is equivalent to \(av_a\log^2(e/a)\to0\). It permits every stated power speed \(v_a=a^{-\theta}\), \(0<\theta<1\). The proof uses the bundle estimate directly in this growing-mass regime; it makes no unsupported substitution into a fixed-argument CLT.

## All-mode exponential estimate

The inherited bound is

\[
\log\mu_\eta(e^{\lambda X_d})
\le\frac{H_d^2\lambda^2}{4(1-|\lambda|r_d)},
\qquad |\lambda|r_d<1.
\]

For \(H_d>0\), the parameter \(\lambda=2\sqrt t/(H_d+2r_d\sqrt t)\) lies strictly inside that radius and gives

\[
\frac{H_d^2\lambda^2}{4(1-\lambda r_d)}
-\lambda(H_d\sqrt t+r_dt)=-t.
\]

Applying both signs proves (7), including its constants. If \(H_d=0\), the diagonal entries \(P(d)_{i\alpha u,i\alpha u}=|d_{i\alpha}|\) show that the array is zero. The infinite-support canonical bound applies to each Hermite array because it belongs to \(\ell^2\); the chosen parameter never uses an unproved endpoint of its admissible interval.

For \(N=n+1\), sampling bounds the coefficient square mass by \(CN\), hence \(H_{a,n}\le CN^{1/2}\). Weighted Cauchy–Schwarz and the Hermite ladder identities give

\[
\|e_n\|_1\le CN^{1/2},\qquad
\|e_n'\|_1\le CN.
\]

For example \(\|xe_n'\|_2^2=n^2/2+n/2+3/4\), so the derivative estimate has the required power. Sobolev gives the stronger bound \(\|e_n\|_\infty\le CN^{1/4}\), and therefore the weaker bound used in the note is valid. The sampling inequality

\[
a\sum_k|e_n(ak)|\le\|e_n\|_1+a\|e_n'\|_1
\]

and the near/far row-kernel split yield (10), uniformly in both the row center and mode. The Schur estimate then proves \(r_{a,n}\le C\sqrt a\log(e/a)N\). All constants depend on the fixed bundle and vector normalization, not on \(a,n\).

With \(t_{a,n}=2Av_aN^{1/4}\), the two normalized thresholds from (7) have powers \(\sqrt A N^{5/8}\) and \(A\sqrt{av_a}\log(e/a)N^{5/4}\). The eventual bound \(\sqrt{av_a}\log(e/a)\le1\) is independent of the mode and \(A\). Thus one uniform constant gives (11) simultaneously for all modes. The square of its coefficient envelope is summable against the \(\mathcal H_{-2}\) weights because \(\sum N^{-3/2}<\infty\).

Finally, for \(q=Av_a\ge1\) and \(x=N^{1/4}\ge1\), \(2qx\ge q+x\). This proves exactly the final estimate in (12), with the displayed finite constant \(C_1\). The countable union bound uses no independence between Hermite modes and no cutoff depending on the mesh. The stronger Hilbert ball has compact closure in \(E\), so this is exponential tightness at speed \(v_a\), not merely ordinary tightness.

## Finite-coordinate principle

Every real finite Hermite linear combination is a vector Schwartz test. Equation (6) therefore supplies the logarithmic Laplace limit \(\chi|\theta|^2/2\) for every finite-coordinate parameter \(\theta\), with no restriction on its fixed magnitude.

The direct finite-dimensional proof is sound. Exponential Markov bounds give a local upper cost \(\theta\cdot z-\chi|\theta|^2/2\); finite covers give compact upper bounds. Coordinate exponential tails give exponential tightness in the finite-dimensional space and extend this to closed sets. For the lower bound at \(z\), tilting by \(\theta=z/\chi\) gives centered logarithmic Laplace limit \(\chi|h|^2/2\). Small positive and negative coordinate parameters force concentration in a fixed neighborhood of \(z\), with an exponentially small complement. Undoing the tilt gives lower exponent \(-|z|^2/(2\chi)-|\theta|\delta\) on a radius-\(\delta\) ball. Thus the full finite-coordinate rate is exactly (13).

## Hilbert passage and strong dual

The finite-coordinate rates increase to the squared unweighted coefficient norm divided by \(2\chi\). A distribution in \(E\) with square-summable Hermite coefficients is precisely the regular distribution of an \(L^2\) function. This identifies (14) with (3), including the infinite value outside \(L^2\).

The rate is lower semicontinuous as a supremum of continuous finite-coordinate rates. Its sublevels are compact in \(E\): the finite heads are bounded, and the squared weighted tails are bounded by a constant times \((N+1)^{-6}\). Their closedness also follows directly from lower semicontinuity. Thus the rate is good.

The compact-set upper argument uses finite-coordinate exponential tests, followed by a finite cover at any common cost below the infimum of the rate. Exponential tightness supplies the full closed-set upper bound. For the lower bound, the compact set \(K_A\setminus O\) is separated from a fixed \(u\in O\) by finitely many Hermite coordinates. A sufficiently small ball about \(\Pi_Nu\) can therefore intersect \(K_A\) only inside \(O\). Its finite-coordinate lower cost is at most \(I(u)\), whereas \(K_A^c\) has strictly larger exponential cost when \(A>I(u)\). Subtracting that latter probability preserves the lower bound. This proves the full Hilbert-space principle without an unproved projective-limit or nonmetrizable-space tightness assertion.

The continuous inclusion into the strong Schwartz dual transfers both bounds directly by preimages of open and closed sets. Every finite-rate point lies in \(L^2\subset E\), so the transferred rate is exactly the stated rate, infinite outside \(L^2\). Compact sublevels have compact images under the inclusion. No stronger topology on \(E\) or unproved equality of Borel sigma-fields is required.

## Actual source and shifted rate

At every fixed mesh, the stronger coefficient array is absolutely summable, and its perturbation Hamiltonian is bounded. The existing DLR and inverse-tilt argument therefore applies unchanged to these actual couplings. Uniform boundedness of that Hamiltonian as \(a\downarrow0\) is unnecessary for this fixed-mesh Gibbs identification. Outward increments are covered by the absolutely summable perturbation argument, while the baseline vector normalization remains fixed.

The tilted logarithmic Laplace limit is exactly

\[
\lim_a\bigl[\Lambda_a(f+g)-\Lambda_a(f)\bigr]
=\chi\langle f,g\rangle+\frac\chi2\|g\|_2^2.
\]

The Cauchy–Schwarz likelihood factor in (17) has the correct exponent \(v_a\chi\|f\|_2^2/2+o(v_a)\). Taking the baseline compact-containment cost arbitrarily large preserves exponential tightness after this finite cost loss. The finite-coordinate argument and Hilbert passage then give \(I_f(u)=\|u-\chi f\|_2^2/(2\chi)\), infinite outside \(L^2\). The rate is good and has the unique zero \(\chi f\); its infimum outside any fixed open neighborhood of that point is positive. The claimed exponential source concentration follows.

## Source-pair information cost

The final actual-file addition (18)–(20) also passes. The log-likelihood identity retains the complete source laws and the fixed baseline normalization. For \(\alpha\ne1\), substituting the quadratic limit into the exact source-ratio formula gives \(D_\alpha/v_a\to\alpha d/2\), where \(d=\chi\|f-g\|_2^2\). At \(\alpha=1\), finite-mesh differentiability follows from boundedness of the source score, and upper and lower secant slopes of the finite convex functions justify convergence of the derivative. This proves the relative-entropy value without assuming derivative convergence from pointwise convergence alone. The midpoint ratio gives the affinity exponent \(d/8\).

For \(d>0\), contraction of the shifted rate onto the normalized log likelihood gives

\[
J_g(z)=\frac{(z+d/2)^2}{2d},\qquad
J_f(z)=\frac{(z-d/2)^2}{2d}.
\]

The deterministic normalization difference converges by (6); arbitrarily small threshold shifts justify applying these rates to the actual likelihood. The closed and open half-lines have the same infimum \(d/8\) at the wrong-decision threshold. Hence both wrong-decision probabilities have that exact exponent. Their sum equals \(1-\operatorname{TV}\), with the tie assigned to the \(g\)-term exactly as written. A sum of two positive quantities with the same logarithmic exponent has that exponent, proving (20). This establishes a matching overlap exponent rather than only the one-sided affinity bound. When \(f=g\), the laws coincide and all displayed costs vanish.

## Scope

The result is a full functional moderate-deviation principle for the fixed elementary vector's contact field, under the explicit speed condition. It proves neither a fixed microscopic-amplitude source limit nor a contact-subtracted displacement limit. The actual Gibbs-law identification and the information costs concern this specific perturbation family. The separation from the original three-dimensional non-Gaussian conformal bulk problem is preserved.
