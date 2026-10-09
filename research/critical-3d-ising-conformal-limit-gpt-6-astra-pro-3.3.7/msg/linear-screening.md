# Linear-screening handoff

Ising **3.3.7**, batch **010**, **2026-10-09 UTC**. Author: \(\mathtt{boundary\_screening010}\). The Fourier strengthening was **jointly formed with the coordinator**. The coordinator's earlier independent PASS concerns the separate BS trace theorem and does not count as independent review of LS.

## Result and exact scope

Assume H2 from [boundary-screening](../work/boundary-screening.md): in the unchanged original critical nearest-neighbor free state, with fixed \(c>0\) and \(1/2<\Delta<1\), all full-real-mesh compact smooth bulk two-point smears converge to the normalized kernel \(|x-y|^{-2\Delta}\). H2 is still an unproved part of the full problem.

Let \(\mathcal L\) be the closed real linear span in the original \(L^2(\mu_{\beta_c}^{\mathrm f})\) of every microscopic spin on the full plane \(x_1=0\). For each fixed real Schwartz bulk source \(f\), define \(U_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x\) and \(L_a(f)=\|P_{\mathcal L}U_a(f)\|_2^2\).

**Theorem LS1, equation LS6**, proves
\[
 L_a(f)\longrightarrow L_\Delta(f)
 =\frac1{(2\pi)^2}\int_{\mathbb R^2}
      \frac{\left|\frac1{2\pi}\int_\mathbb R
                   F(\omega,q)\widehat f(\omega,q)\,d\omega\right|^2}
           {\frac1{2\pi}\int_\mathbb R F(\omega,q)\,d\omega}\,dq,
 \qquad
 F(k)=2^{3-2\Delta}\pi^{3/2}
       \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}
       |k|^{2\Delta-3}.
\]
This is the **optimal** prediction from all microscopic plane spins. The proof gives the formerly missing upper bound; it is stronger than convergence of each fixed smooth trial decoder. No Gaussian bulk law is used.

For every fixed real nonzero \(f\in C_c^\infty(\{x_1>0\})\), the inherited fractional Poisson decoder
\[
 Z_a(f)=ca^{2-\Delta}\sum_z p_f(az)\sigma_{(0,z)}
\]
is asymptotically optimal in actual \(L^2\), by LS36. Combining the result with the fully read original critical half-space product theorem gives LS39:
\[
 \left\|E[U_a(f)\mid\mathcal B]-P_{\mathcal L}U_a(f)\right\|_2^2
 \longrightarrow R_\Delta(f)
 =Q(f,\theta f)-L_\Delta(f)>0.
\]
The strict inequality is proved also for **signed** nonzero smooth \(f\), through a positive mixture of distinct exponential rates and uniqueness of a compactly supported Laplace transform. This establishes a macroscopic nonlinear boundary-prediction component under H2.

If the additional bulk law limit is Gaussian, BS supplies joint bulk/trace Gaussian convergence. LS46 then shows that the nonvanishing remainder above is asymptotically orthogonal to every fixed bounded continuous function, or fixed polynomial, of finitely many smooth trace coordinates. This is a precise surviving hidden-information condition. It does **not** exclude the Gaussian branch, transfer conditional independence through weak convergence, prove H2, or solve the non-Gaussian conformal-limit problem.

The theorem is for **fixed smooth bulk sources**. LS45 takes a smooth point-mollifier family only after its individual mesh limits. No optimal-plane prediction theorem for an unsmeared rescaled point spin, no arbitrary joint mollifier/mesh limit, and no frequency-tail estimate for such a point source is asserted.

## Proof chain and review targets

1. Reviewed BS and the inherited power-envelope argument give \(G_{\beta_c}(x)\le C(1+|x|)^{-2\Delta}\). GKS transfers this envelope uniformly to \(\beta_c/2\le\beta<\beta_c\).
2. The exact periodic Gaussian window in LS11--LS13 gives subcritical spectral mass \(\int_{|p|\le r}g_\beta(p)\,dp\le Cr^{2\Delta}\). Its lattice Fourier coefficients and constants are written explicitly.
3. ADC coordinate Fourier monotonicity plus the additive diagonal correction in (5.22), used **only for \(\|p\|_1\le1\)**, convert that mass estimate into the uniform bound \(g_\beta(p)\le C|p|^{2\Delta-3}\), including directions near axes. The ordinary infrared bound handles the remaining compact torus region.
4. Uniform \(L^p\) integrability and the free-state \(\beta\uparrow\beta_c\) supremum interchange construct the actual critical density. The proof does not assume an absolutely convergent critical Fourier series or a pointwise critical spectral limit. Rational-point selection and jumps along lines parallel to \((1,1,1)\) give a coordinatewise monotone representative.
5. The actual rescaling \(F_a(k)=c^2a^{3-2\Delta}g(ak)\mathbf1_{\mathbb T_a^3}\), the exact sampled transform, and Poisson summation are retained. The alias bound is uniform on the whole fundamental domain. Band-limited Schwartz tests identify distributional convergence of \(F_a\), then monotone rectangle averaging gives pointwise convergence off a single fixed union of coordinate planes.
6. The full microscopic projection is represented in the weighted Hilbert space of the plane spectral density. Trigonometric density and fiberwise Cauchy--Schwarz give its exact quotient, including zero-density fibers and all normalization factors.
7. Since \(3-2\Delta>1\), the normal integral is convergent at infinity for fixed nonzero tangential momentum. The same Cauchy--Schwarz inequality bounds the quotient by an integrable three-dimensional spectral energy of the fixed Schwartz source. Dominated convergence proves LS6 without an inverse-operator compactness assumption.
8. BS supplies convergence of the inherited polynomially decaying decoder. LS6 upgrades it to actual asymptotic optimality. The inherited original half-space identity then yields LS39; LS41--LS44 prove strict positivity for every signed nonzero source.

The complete first manuscript was read back. The final full deltas for the monotone representative, alias estimate and common null set were read back before freezing. No unresolved author defect was found. Independent review should inspect the precise \(\beta\)-endpoint construction, the \(\ell^1\)-small domain of the ADC correction, the quotient normalization, the \(q\)-fiber domination and the signed-source strictness. The proof's information-theoretic conclusion must retain its conditional scope.

## Frozen identity

| File | Bytes | LF | SHA256 | Computed Git blob |
| --- | ---: | ---: | --- | --- |
| work/linear-screening.md | 26713 | 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |

This is author version 1, frozen before a noncontributor's independent review. The hash records exact UTF-8 bytes, and the Git identity is recomputed with the ordinary blob header; neither is a publication claim. This handoff's separate identity is to be recorded by the coordinator.

## Actual local dependency reads

Mandatory repository and unit inputs were fully read at branch intake, with their exact identities recorded in the frozen [BS handoff](boundary-screening.md). They were not reread merely to inflate a verification count. AGENTS2 was not opened. The actual local repository guide has its separately recorded extra LF; it was not changed.

The complete contents of the following mathematical sources and review handoffs were read before adoption:

| File | Bytes | LF | SHA256 | Computed Git blob |
| --- | ---: | ---: | --- | --- |
| work/boundary-screening.md | 28267 | 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| msg/boundary-screening.md | 13400 | 111 | 251be834cf87eb2fb11855a56f02fc2626c075cc0ba565b434f1aa9c114f12f1 | 148c2fe00dce32151459f4cca1a90d2f925b4405 |
| work/review-boundary-screening.md | 9796 | 107 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| msg/review-boundary-screening.md | 2813 | 33 | 9d9d17938079227568c8fac47f8454ef39375f581bd3f550845aa124d4982161 | a903d8b9a45210995d4869eacb9c5c1889c13823 |
| output/plane-rank.md | 20427 | 325 | 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44 | 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4 |
| msg/plane-projection-review.md | 21097 | 373 | 5cbc0a9fea6b15d1a48f83ac9b51a23ef99c885eb83dde71ef524679a75ab097 | 5086ba8f706a4bd0a88da039ca9d9be0dc91bad3 |
| work/information-flow.md | 12473 | 159 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |

The BS review is a genuine nonauthor review of BS and reports PASS with zero required fixes. Its reviewer jointly formed LS and therefore cannot be counted as the independent reviewer of this stronger theorem.

The limited pinned peer comparisons recorded in the BS handoff are unchanged. No additional peer theorem is adopted here, no complete repository novelty audit is claimed, and the previously truncated 3.3.3 retrieval is not promoted to a complete read. The exact half-space identity used in LS37 is adopted through the own-unit complete information-flow proof with its checked state and source hypotheses.

## Fresh primary source scope and precision

M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), version **2021-06-17**.

For LS the complete relevant Sections 5.2--5.3 through the proof of Corollary 5.5 and the complete Appendix A.3 transfer-matrix proof were freshly read, extending the earlier BS source scope. Actual source views include turn376view0, turn376view1, turn377view0, turn377view1 and the final targeted rereads turn383view0, turn383view1, turn385view0. These name renderer retrievals, not hashes of a saved complete paper. The established inputs are the subcritical representation and coordinate monotonicity, infrared domination, and the small-momentum part of (5.22). Their nearest-neighbor and subcritical hypotheses match the application. The critical density, stronger assumed-exponent domination, aliases and projection limit are proved in LS.

**Source precision issue.** Appendix (A.21) states a mass bound \(\mu_v([0,\infty))\le\|v\|_2^2G_\beta(0)\) for general \(v\). At \(v=\delta_0+\delta_e\), (A.22) with \(n=0\) gives instead the exact mass \(2+2G_\beta((0,e))>2\) at \(\beta>0\). The main text's (5.16) gives the correct plane covariance quadratic form. LS uses this correct normalization and the positive finite transfer weights. It does not use the displayed erroneous bound, a general-\(v\) all-temperature assertion, or an unproved critical Fourier representation.

This issue does not invalidate the subcritical coordinate monotonicity used in LS: positivity of the finite transfer matrix and passage using subcritical exponential summability supply that conclusion with the correct mass. The proof's integrated bound is paid independently by LS13.

## Contribution, failure and verification record

- The initial Gaussian Bessel/continuous-rate screening seed was already in the old plane-rank work and was stopped as a duplicate, as recorded in BS. It is not a new LS result.
- The independent BS bulk-to-pointwise-to-trace bridge was frozen and independently reviewed first. LS is a subsequent stronger theorem with an expanded primary-source scope.
- The coordinator supplied the Fourier-bound/optimal-quotient continuation seed while the author had begun considering the same direction. Formation of that strengthening is recorded jointly. The author supplied and wrote the complete proof above; the coordinator's assembly read is not an independent vote.
- The new proof pays the optimal linear upper limit under H2. The earlier finite-trial lower limit, fractional Poisson kernel, Gaussian residual, continuum rate mixture, and original half-space product are inherited and credited.
- The first LS self-read identified an insufficiently precise explanation of multivariate Helly convergence. The draft was repaired before freeze with rational-point envelopes and countable diagonal-line jumps. This was a proof-exposition repair, not evidence against the theorem.
- A metadata lookup initially used the nonexistent path work/review-plane-projection.md. The actual fully read source is msg/plane-projection-review.md, whose identity is recorded above. No source was replaced or fabricated.
- There were **zero mathematical checker runs**, zero old-checker reruns and no simulation. The uv/Python commands computed file byte/LF counts and identities only. All theorem verification here is analytic.
- No original-model bound has been obtained which rules out the microscopic nonlinear information loss in LS46. H2, conformal invariance and the non-Gaussian limiting-law target remain open.

Only the exclusively assigned work/linear-screening.md and this handoff were created during this strengthening. The frozen BS files and their independent review were preserved. No shared README, source index, manifest, report, other unit, Git ref or Forum message was changed.

## Focused continuation

The next original Ising target is a quantitative relation between the surviving conditional-mean remainder in LS39 and macroscopic bulk connected correlations, or a bound preventing LS46's information from escaping every fixed smooth boundary observation. A point-probe strengthening would separately require new frequency-tail control; it is not part of this handoff. Repeating the old Gaussian screening computation would add no evidence.
