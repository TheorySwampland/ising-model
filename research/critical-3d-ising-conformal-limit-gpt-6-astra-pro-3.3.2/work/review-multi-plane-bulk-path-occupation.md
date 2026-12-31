# Complete nonauthor review of the multi-plane bulk path occupation manuscript

2026-10-08 UTC. Unit Ising 3.3.2. Reviewer: batch71_recovery. Reviewed author: root. Root is the sole author of the new MPO manuscript. This reviewer did not supply its bulk sampled-path construction, finite-union trace argument, parallel-level measurability argument, or random-plane estimator. Before authoring began, root expressly kept this reviewer outside those new derivations. The reviewer is an earlier coauthor of TDC and OCL, and of other named antecedents including NKO; these dependency roles are disclosed and are not independent reviews of those antecedents. This is the complete independent review of the new MPO proof, not a fresh independent audit of the whole inherited spectral program.

**Verdict: the mathematical theorem and all 36 displays PASS, subject to the one required source-scope qualification S1 below. Required mathematical corrections: 0. Required source/attribution-scope corrections: 1. Required artifact corrections: 0.** The author has accepted S1, but the present record reviews the unchanged actual raw object. It does not assert that a corrected canonical object or its final binding already exists. The correction limits an OCL attribution; it neither supplies a missing proof of the new multi-plane theorem nor changes a displayed formula.

## 1. Exact object, actual reading and scope of this review

The reviewed immutable object is repository TheorySwampland/ising-model, actual Git blob 61acec83f39ca06a703747d90669b8366184ac91, proposed path work/multi-plane-bulk-path-occupation.md. Actual whole fetch completed at 2026-10-08 22:27:26 UTC. Its complete returned text was independently checked:

| Property | Actual value |
|---|---|
| UTF-8 bytes | 30,501 |
| Literal LF characters | 392 |
| CR characters | 0 |
| Terminal LF | yes |
| SHA-256 | d891d6b41fdf99851d171301888f001aa51d46c7722e580dd3ecc751dda85407 |
| Computed Git blob | 61acec83f39ca06a703747d90669b8366184ac91 |
| Numbered displays | all 36, MPO1 through MPO36, in order |

I read the entire actual raw body: lines 1–140, 140–275 and 275–392, including all theorem clauses, every numbered and unnumbered mathematical argument, source ledger and final historical paragraph. The overlap at the cut boundaries is intentional. I checked the powers and factors in the Fourier convention, terminal-source moments, means, mixed moments, trace normalization, Schur variational formula and random-plane trial. I also independently opened and read the primary selections and actual canonical dependency selections recorded in Section 10. A full hash check is not represented as a full semantic reading of a dependency.

This review concerns the auxiliary continuum law for each fixed actual kernel. The raw expressly excludes a new theorem identifying original Ising multi-plane current occupations, a new deficit-collapse result, or preservation of nearest-neighbor path geometry. Those exclusions are mathematically necessary and are maintained. Neither COT nor P333 RLS is used as an input to the new proof.

## 2. Required source-scope correction S1

The exact raw line 268 is:

> For one plane, MPO6 and MPO7 are exactly OCL's common functional and mean; uniqueness of Laplace functionals identifies that marginal with OCL's separately constructed plane Hunt occupation law. No need to identify the individual realizations or their sample paths is implied.

Required replacement:

> For the original centered plane \(P_0=\{0\}\times\mathbb R^2\) with the prescribed Gaussian weight, MPO6 and MPO7 are exactly OCL's common functional and mean; uniqueness of Laplace functionals identifies that marginal with OCL's separately constructed plane Hunt occupation law. The other affine-plane marginals are supplied by the present MPO construction, without attributing that extension to OCL. No identification of individual realizations or sample paths is implied.

Reason: the actual OCL theorem fixes \(P_0\), its prescribed Gaussian weight and \(h=s\,b|_{P_0}/\sqrt{\theta v}\). MPO allows translated planes and different fixed centers as well as rotations. Its new construction proves those marginal laws, but the previously published OCL statement cannot be credited with that whole affine-plane extension without a separate argument. Qualifying the attribution as above is enough; no modification of the new construction or theorem is required.

The author explicitly accepted this correction after receiving the review finding. The accepted workflow keeps raw 61acec83f39ca06a703747d90669b8366184ac91 unchanged and records S1 as a distinct canonical source-scope edit, separate from any historical or navigation additions. Future canonical verification must retain the count “source-scope 1”; it must not reset this review to PASS 0/0. All 36 complete displays are to remain byte-identical. This record does not perform that later verification.

## 3. Kernel, bulk form, calibration and statement: MPO1–MPO12

MPO1 has the correct Fourier constants. With the ordinary transform \(\widehat u(k)=\int e^{-ikx}u(x)\,dx\) and the Bochner convention \(\kappa(x)=\int e^{ikx}F(k)\,dk\), convolution by \(\kappa\) has multiplier \((2\pi)^3F\). Its inverse multiplier is therefore \(\Psi=1/((2\pi)^3F)\), and Plancherel gives the factor \((2\pi)^{-6}\) in the bulk form. The regularity, transience, extended Hilbert space, smooth compact core and positive kernel are adopted from the exact TDC dependency, not inferred again from cubic symmetry. The use of radiality in transporting plane diagonal blocks is legitimate under that adopted theorem.

MPO2 retains the extended-energy potential \(b=Gw\) and \(\mathcal E(b,u)=\int wu\). The proof never upgrades \(b\) to an ordinary bulk \(L^2\) function. Positivity and \(b\le1\), together with \(v=\mathcal E(b,b)=\int wb\), are enough for the new path and surface calculations. MPO3 uses the genuine spectral trace \(m=\int Fdq\); it is not an arbitrary restriction of a distribution.

MPO4–MPO5 use the actual surface Revuz measures \(\mu_j=a\,dy/\theta\). Passing between \(L^2(\mu_j)\) and \(L^2(dy)\) multiplies by \(s/\sqrt\theta\), so the kernel factor \(1/\theta\) and vector factor \(1/\sqrt{\theta v}\) are correct. Each diagonal block has norm one because translation does not change the covariance difference and bulk radiality permits any plane orientation. Different Gaussian centers in a fixed plane only translate the weighted diagonal operator. A finite coupled block operator has norm at most the number of labels; the manuscript correctly does not give it the single-plane norm-one calibration.

Repeated physical planes are assigned the same parametrized measure and the same occupation variable. Their block rows may be redundant. The theorem allows this and uses the inverse-square-root form on the kernel orthogonal complement. It does not incorrectly assert injectivity with repeated labels.

I checked all parts of the theorem against their proofs below. MPO6 is a joint Laplace identity for every fixed bounded nonnegative Borel list on the already constructed probability space. MPO7 is its exact mean measure. MPO8 is a statement about joint zero occupation, rather than topological avoidance. MPO9 defines only a jointly measurable field of parallel total masses; it does not claim a jointly measurable uncountable family of full random measures. MPO10 distinguishes the deterministic energy potentials \(Z_r\) from the random masses \(M_r\). The constants in MPO11–MPO12 have the correct factors and are finite for a fixed kernel, without a uniform-over-kernels assertion.

## 4. The actual path law and surface additive functionals: MPO13–MPO17

MPO13 is a legitimate positive probability measure obtained by integrating original Hunt-path laws against the initial weight \(w(x)dx\), terminal weight \(w(X_t)\), and ordinary Lebesgue time. Its total mass is exactly \(\int wGw/v=1\). The sampled time is finite because the measure is defined on finite real \(t\), and there is no mass at zero from Lebesgue integration. This does not require \(E_{\mathbf Q_w}T<\infty\). Most importantly, neither the definition nor the subsequent proof treats the selected \(T\) as a stopping time for the original \(E_x\) process.

The ordinary Green identity gives MPO14 directly by inserting the two endpoint indicators. The terminal source weight is essential: omitting it would change both the endpoint law and the two-sided factors \(B_iB_j\) in later moments. The new endpoint law is only a continuum source-pair density. It is not an original-current coupling or an assertion of trajectory convergence.

The surface measure checks in MPO15 are sufficient. Near a plane, the singularity is bounded by \((r^2+\ell^2)^{-3/4}\), whose integral over a two-dimensional disk of radius \(\epsilon\) is uniformly \(O(\epsilon^{1/2})\), including off-plane evaluation at normal distance \(\ell\). Outside that disk the covariance is bounded, and the Gaussian surface mass is finite. This proves a bounded potential and finite self-energy. The finite-energy-integral inequality follows using the energy potential, Cauchy–Schwarz and the Dirichlet contraction for the absolute value. Thus the measures charge no polar set and are smooth; finite sums and bounded nonnegative Borel multiples remain admissible.

The adopted Revuz/PCAF correspondence is stated with the appropriate quasi-continuous and exceptional-set conventions. MPO16 is the actual Green-potential identity. The bounded plane densities used in the proof produce continuous potential versions: the uniform contact split controls the singular part, off-contact kernel continuity controls compact sets, and the Gaussian surface tail controls the rest. This removes an otherwise possible ambiguity when a potential is evaluated at another singular surface.

For a prescribed countable family, the union of the properly exceptional starting sets is still exceptional and has zero Lebesgue measure. The initial \(w(x)dx\) therefore avoids it, as does the resulting source-weighted path law. The physical support of \(dA^j\) is sufficient; no claim that topological support equals quasi-support at every point is needed. Off-plane coordinates in MPO17 do not matter. The integral defines the pushforward of a positive Stieltjes measure. Its total expectation is subsequently proved finite by the first moment, hence the measure is finite almost surely and Radon on \(\mathbb R^2\).

The common exceptional set is chosen for the base PCAFs, not anew for each potential. Once their pathwise finite measures exist, all bounded Borel \(q\) are evaluated as ordinary integrals against those measures. An identity for any prescribed deterministic \(q\) can have an intermediate quasi-everywhere potential version without introducing an uncountable union of exceptions into the theorem. The claimed common law and the bounded-Borel scope are therefore supported.

## 5. Ordered moments and analytic continuation: MPO18–MPO21

The critical use of Fitzsimmons–Pitman Eq.(21) is valid for the true lifetime \(\zeta\) of the Hunt process. Its right-continuous paths and complete separable state space supply the paper's stated additional hypothesis. The calculation does not apply that identity at the sampled \(T\). Instead it retains the terminal integral \(\int_0^\zeta w(X_t)\,dt\) inside the shifted future functional. I independently read the actual source around Eq.(21) and the terminal-weight example Eq.(32), including the distinction between a Markov killing time and an arbitrary selected time.

For a continuous additive functional, time diagonals have zero Stieltjes mass. Integrating the ordered \(n+1\) insertions and splitting at the first produces the recurrence \(u_{n+1}=(n+1)G_\sigma u_n\), with \(u_0=b\). Thus \(u_n=n!G_\sigma^n b\), exactly MPO18. The shifted future functional includes the remaining insertion times and the terminal \(w\)-weighted time integral. All integrands are nonnegative, and boundedness of the plane potential operator on bounded functions makes the iterative functions bounded. Tonelli and monotone lifetime/time-cutoff limits are sufficient.

After integrating the initial \(w\), kernel symmetry moves its first Green factor onto the initial surface point, producing another \(b\). This gives MPO19 with \(n!\), the vector \(r=M_{\sqrt q}h\), and the operator power \(C^{n-1}\). The \(n=1\) formula is exactly \(\int aB_j^2q_j/(\theta v)\), so it pays the total-mass finiteness and mean measure claimed earlier. No extra endpoint-orientation factor is present.

The moment estimate gives a positive exponential moment for sufficiently small strength. Monotone summation first establishes that positive exponential moment, which then justifies the alternating Laplace series. The result is \(1-t\langle r,(I+tC)^{-1}r\rangle\). Both sides are holomorphic in the right half-plane. The identity theorem therefore pays every fixed positive strength, without asserting any invalid power-series convergence there. The case \(C=0\) is harmless: the second moment is zero, hence the random mass and its first moment vanish and \(r=0\).

For two different insertions, the two ordered terms are equal after interchanging the surface variables and using symmetry of the Green kernel. This yields the factor \(2/v\) in MPO21, even for \(i=j\). It is the second ordinary moment, not a covariance with its mean product subtracted. I checked that the same factor appears in the parallel-level expression MPO27.

## 6. Full energy trace, compactness, faithfulness and strict zero atom: MPO22–MPO26

The trace is established on the full extended energy space. Starting with compact smooth plane forcing, its bulk potential has energy \(\langle\xi,K_{jj}\xi\rangle\). The energy pairing with a smooth bulk function gives the asserted trace. Cauchy–Schwarz and the diagonal norm-one bound extend this map continuously to all of \(\mathcal H\). Energy convergence has a quasi-everywhere convergent subsequence, and the smooth surface measure ignores the exceptional set; this identifies the extension with the actual quasi-continuous trace rather than a separately defined boundary symbol. This is consistent with the already adopted TDC trace domain.

The adjoint potential and cross-block identities extend by density, yielding \(\mathcal T\mathcal T^*=K\) and \(h=\mathcal Tb/\sqrt v\). Each \(\mathcal T_j\) is compact because \(\mathcal T_j\mathcal T_j^*=K_{jj}\) is compact; the finite direct-sum map and \(K\) are compact. Positivity of the full block covariance is paid by this energy factorization, not by an entrywise positivity argument.

The faithfulness proof is valid for distinct physical planes. A forcing vector gives a finite signed surface measure with every required linear exponential moment: for each \(A>0\), Cauchy–Schwarz bounds \(\int e^{A|\iota_jy|}s(y)|\xi_j(y)|\,dy\) by \(\|\xi_j\|_2(\int a(y)e^{2A|\iota_jy|}\,dy)^{1/2}<\infty\). This is the precise exponential-moment meaning needed in raw line 242; no assertion of integrability of \(e^{A|x|^2}\) for every \(A\) is used. Its Fourier transform is entire in the three complex variables. The energy identity for compact smooth forcing follows by spectral Gaussian regularization and the integrable plane contact estimate. Approximation in the direct-sum \(L^2\) norm gives total-variation convergence of the signed measures, uniform convergence of their Fourier transforms on real space, and convergence of their energies by boundedness of \(K\). Fatou therefore preserves the needed zero-energy implication for general forcing.

Since actual \(F\) is positive on a real open set, zero spectral energy forces the continuous entire transform to vanish there; analytic uniqueness then makes it vanish everywhere. Fourier uniqueness gives zero signed measure. Distinct plane surface measures are mutually singular away from their pairwise lines of intersection, which have zero surface measure, so each component forcing is zero. This argument makes no unsupported assertion that a block compression is an invertible pointwise kernel.

MPO24 is the correct complete variational supremum: the vector \(h=\mathcal Tb/\sqrt v\) corresponds to the energy projection of \(b\) onto the closed range of \(\mathcal T^*\). The supremum is \(\|P_\mathcal Sb\|_{\mathcal E}^2/v\), with no ordinary \(K^{-1}h\) assertion. It remains valid when repeated labels create a kernel. Letting the common constant potential tend to infinity in the already proved Laplace identity gives MPO25 by spectral monotone convergence and probability monotone convergence. This is the simultaneous zero-measure event because the measures are positive.

The strict lower bound MPO26 is correctly proved using a smooth nonzero nonnegative test in a bulk ball disjoint from the finite union. Its actual trace vanishes, making it orthogonal to the trace-potential subspace. Its pairing with \(b\) is \(\int wu>0\), and its finite positive energy gives the stated Cauchy–Schwarz lower bound. This argument remains valid for a nonlocal bulk form. Conversely \(h\ne0\) gives positive projected energy and hence \(p_0<1\). These are statements about occupation zero, not about inability of a jump path to cross a plane.

The sole correction S1 applies to the following paragraph about OCL. For the original centered plane its marginal identification is sound by uniqueness of the common Laplace functional. The new proof itself covers other affine planes.

## 7. Parallel masses, measurable versions and dense recovery: MPO27–MPO31

MPO27 follows from MPO21 and uses the correct factor \(2/(v\theta^2)\). It is jointly continuous in the two levels. On the small tangential diagonal, \(|y-z|^{-3/2}\) is a common integrable majorant, independently of normal separation. Away from that diagonal, continuity of \(\kappa\) and \(b\) and Gaussian domination apply. The same bound is uniform over the level parameters because \(b\le1\) and the kernel is bounded on complements of neighborhoods of the origin. Expanding \(E|M_r-M_t|^2\) gives MPO28, including the uniform second-moment bound.

The manuscript correctly avoids an uncountable union of exceptional sets. Rational-level PCAFs are first placed on the one probability space. Their \(L^2\)-continuous extension supplies each real level. Comparison with any specified real-level PCAF uses only a countable family and the mixed second moment, so the extended variable agrees with that PCAF almost surely. Finite-dimensional distributions at any prescribed finite real list are preserved.

The rational step-map construction pays joint measurability. Uniform continuity on expanding compact parameter intervals permits the summable squared-error bound \(2^{-4n}\). For each fixed parameter, Markov's inequality and Borel–Cantelli give convergence to its \(L^2\) extension. Defining the value by the finite pointwise limit, and zero otherwise, is jointly measurable and nonnegative. It agrees at each specified parameter, which is what a modification requires. No simultaneous pathwise continuity or continuity of the original local-time field is claimed or needed.

The Gaussian layer integral is then a measurable bounded variable. The map \(x\mapsto1-e^{-\alpha x}\) is Lipschitz on the nonnegative axis, so its field is \(L^2\)-continuous. On a compact level interval ordinary quadrature converges in \(L^2\); outside it the integrand is bounded by one and the deterministic Gaussian tail pays the error. This justifies the quadrature used in the later probability argument.

MPO29 has the correct energy normalization, with no factor \(\theta\) because \(Z_r\) is the potential of \(a\,dS_{P_r}\), not of \(\mu_r\). The Fourier difference is dominated by \(4|\widehat a(p)|^2m(p)\), which is integrable. This gives energy continuity and constant energy norm. The Bochner integral in MPO30 exists by the finite integral \(W_1K_0^{1/2}\). Its pairing with compact smooth bulk tests is \(\int wu\), so energy density identifies it with \(b\). Jensen's inequality in this Hilbert space gives \(v\le W_1^2K_0\).

Each observed level's trace-potential range contains its \(Z_r\), by choosing the forcing \(\sqrt\theta\,s\). Dense levels therefore approximate every \(Z_r\), and the Bochner identity places \(b\) in their closed span. Increasing projection convergence proves MPO31. Continuity of probability under decreasing events gives zero probability for simultaneous zero occupation on the prescribed dense countable family, while every finite subfamily has a positive zero probability. There is no contradiction between these quantifiers.

## 8. Random independent levels and the exact estimator: MPO32–MPO36

The finite positive prior in MPO32 is kept independent of the bulk path. Conditional on that path, independent draws of levels give MPO33. A repeated draw refers to the same mass, with its strength repeated in the exponent. It does not introduce an independent copy of the plane occupation. The repeated-label block operator in the earlier theorem has exactly this interpretation.

For the observed list, \(\beta=b/\sqrt v\) has unit energy. Expanding the square in MPO34 gives the positive Hessian \(K+\alpha^{-1}I\) and the exact Laplace residual \(1-\alpha\langle h,(I+\alpha K)^{-1}h\rangle\). The positive noise penalty makes this minimization valid with repeated planes. It is a deterministic energy-space identity and does not assume a Gaussian spin or field law.

The trial forcing in line 348 has the right coefficient: \(\xi_i=W_c\sqrt\theta\,s/(N\sqrt v)\) maps under the adjoint to \(W_cZ_{S_i}/(N\sqrt v)\). Its noise penalty is \(W_c^2\theta A_0/(N\alpha v)\). The independent Hilbert-space sample average has mean \(b_c/\sqrt v\); consequently its cross term with \(b-b_c\) has zero expectation. Its variance is \((W_c^2K_0-\|b_c\|_{\mathcal E}^2)/(Nv)\), a nonnegative numerator. These are exactly the two terms in MPO35, with no omitted factor \(N\), \(\theta\) or \(v\).

Averaging the variational upper bound gives MPO36. Positive Gaussian quadrature gives \(W_c\to W_1\), \(b_c\to b\) in energy and the random clipped average in \(L^2\). For every fixed integer \(N\), the power function is bounded and Lipschitz on \([0,1]\), so the passage to MPO11 is justified. Only after this established auxiliary-law inequality is \(N\) increased. There is no original-model prelimit observation-number interchange.

The positivity assertion for all \(\alpha>0\) is paid on one event: positivity at \(\alpha=1\), together with the elementary pointwise comparison with \(\min(1,\alpha)(1-e^{-x})\), implies every positive \(\alpha\). For MPO12, \(N=\lfloor(2c)^{-1}\rfloor\), \(0<c\le1/2\), satisfies \(N\ge(4c)^{-1}\) and \((1-c)^N\ge1-Nc\ge1/2\). The constant eight follows. No independent-layer theorem from the original Ising law is imported.

## 9. Complete display audit and original-model boundary

| Displays | Audit result |
|---|---|
| MPO1–MPO3 | Exact Fourier factors, extended source, genuine plane spectrum; adopted TDC/PFI scope maintained. |
| MPO4–MPO5 | True surface measures, \(1/\theta\) kernels, \(1/\sqrt{\theta v}\) source; finite-family norm and repeat-label scope correct. |
| MPO6–MPO8 | One common finite-family Laplace law, exact mean, finite-energy hard atom; injectivity limited to distinct planes. |
| MPO9–MPO12 | Measurable parallel mass field, correct \(W_1,A_0,K_0,D_0,D_1\), all-\(N\) and small-tail constants. |
| MPO13–MPO17 | Normalized sampled finite-time path law, endpoint density, smooth plane measures, PCAF Green identity and actual random measures. |
| MPO18–MPO21 | Terminal-weight ordered insertion with \(n!\), valid small-strength series and continuation, factor-two mixed moment. |
| MPO22–MPO26 | Whole extended-energy trace, compactness, complete variational supremum and strict finite-union zero probability. |
| MPO27–MPO31 | Correct mixed parallel moment, \(L^2\) continuity, Fourier energy continuity, Bochner identity and dense-family recovery. |
| MPO32–MPO36 | Independent prior on common masses, repeat handling, exact Schur variational formula, trial variance/noise and limiting bound. |

The unnumbered arguments about countable exceptional sets, Borel tests, entire Fourier transforms, repeated planes, lack of a sampled stopping time and lack of sample-path continuity were all included in this review. No mathematical correction was found in them.

The conclusion is an unconditional compatibility theorem at the actual covariance-kernel level. It is stronger than assembling separate one-plane mixtures: there is one source-weighted bulk-path probability law with all finite-family Laplace functionals, a prescribed countable collection of plane measures, a measurable parallel mass field and random-layer anti-concentration. The latter property coexists with positive zero occupation for every fixed finite collection.

This does not prove joint occupation convergence for original Ising currents, or that an auxiliary jump path retains nearest-neighbor connectivity. It also does not prove an original source/rate comparison for microscopic multi-plane experiments, a Binder floor, a nonlinear conditional-prediction limit, all-real-mesh convergence, a pure scaling exponent or conformal covariance. COT and RLS retain their independent original-model scopes. The manuscript states these boundaries explicitly; I did not replace them with stronger claims.

## 10. Exact dependencies and actual primary reading

All repository dependency checks used immutable actual objects. Whole-body fetching and hash verification below are distinct from the indicated semantic selections.

| Dependency | Actual identity | Fresh reading in this review |
|---|---|---|
| TDC canonical | Git 27965b2fb4637e65c1615d1e7cc52c95d9871bd4; 24,425 B /276 LF; SHA-256 dd6c2f1cc04c67ad798f41be5da6cc1dfdfb13e463f69c81b685e9a71824071b | Complete selected lines 1–168: role/banner, actual kernel, Stieltjes-to-bulk-form construction, regularity/transience, extended source and actual plane trace/Green identification. I am an earlier coauthor; this is dependency inspection, not an additional independent TDC review. |
| OCL canonical | Git b3343bbe1f96ac9d39ffe6aad159faa1c7e60ea4; 29,039 B /347 LF; SHA-256 c107fd56bca811e1f93284f08df445d1926e66755a74c4b244cbe032384af32c | Complete selected lines 1–111: exact original centered-plane objects, theorem/full Borel functional and means, source/domain setup and start of energy extension. This establishes the precise scope relevant to S1. I am an earlier coauthor; no new independent OCL review is claimed. |

The present dependency reading does not re-audit the base arbitrary-tangent theorem, all of PFI, the full TDC reciprocal-function primary references, or all old reviews. The new MPO proof takes the published TDC/OCL statements at their explicit mathematical scopes. The reviewer checked the needed canonical statements, rather than attributing a larger audit to earlier involvement.

Fresh primary selections were actually opened and read:

- Liping Li, *Generalizing Dirichlet-to-Neumann operators*, https://arxiv.org/pdf/2202.10914, observed v1 at the retrieved PDF's line 0. Read extracted lines 223–374 completely: setup and extended Hilbert decomposition, the smooth-measure/PCAF and trace framework, quasi-support versus topological support, and the stated trace-generator theorem with proof. This supports the correspondence used by MPO. No full-paper or cited-book proof audit is claimed.
- P. J. Fitzsimmons and J. Pitman, *Kac's moment formula and the Feynman–Kac formula for additive functionals of a Markov process*, author PDF https://www.stat.berkeley.edu/~pitman/kac.pdf. Read extracted lines 215–338 and 403–550 completely. I specifically checked Eq.(21)'s path/state-space hypothesis, ordered insertion/product moments and the terminal-source example Eq.(32). The source does not authorize treating MPO's sampled \(T\) as a stopping time; MPO instead derives its own valid terminal-integral recurrence using the genuine lifetime. This is a selected-source check, not a full article audit.
- Z.-Q. Chen, M. Fukushima and J. Ying, *Traces of symmetric Markov processes and their characterizations*, https://arxiv.org/pdf/math/0606784. Read selected extracted lines 3862–3946 completely: exceptional/polar-set conventions and the stated symmetric-process framework. I did not newly audit the remainder of the 53-page paper or use these lines as an independent proof of every general Dirichlet-form theorem.

The raw whole-body reading, display verification, dependency selections and primary selections were recorded complete by 2026-10-08 22:31:08 UTC; the subsequent detailed review text expands that completed check. No simulation, finite-graph enumerator or mathematical proof program was used. Byte/hash computations verify artifacts only.

## 11. Disposition for later canonical binding

Keep the actual raw body and its identity intact. Apply only the explicit S1 source-scope qualification, plus separately identified historical/navigation additions if the publisher chooses those. An eventual mapping must show the exact old/new line, preserve every other mathematical statement and all 36 complete displays, and distinguish the source correction from nonmathematical history.

The later final binding is not performed here. It must be based on actual canonical and mapping objects, not expected hashes or a verbal assurance. The final review should retain this entire raw-review prefix unchanged and append the actual canonical verification, continuing to report mathematical corrections 0 and required source-scope corrections 1. Until that event, this record is a complete raw mathematical review with the one accepted, still separately verifiable source correction.

## Final canonical binding appendix — same complete nonauthor reviewer

Binding date: 2026-10-08 UTC. Reviewer: batch71_recovery. This appendix is appended to the actual complete 29,894-byte /162-LF raw-review prefix without deleting, editing, rewrapping or renumbering any prefix byte. Statements in that prefix about a pending canonical object or future binding describe its earlier review freeze. The present appendix records the later actual verification. It is not another independent review vote.

**Final verdict: PASS after incorporation of S1. Required mathematical corrections: 0. Required source/attribution-scope corrections: 1, now incorporated exactly. Required artifact corrections: 0.** The one source correction is not erased from the review counts by its subsequent implementation. The manuscript's multi-plane theorem and all 36 displays retain the mathematical approval recorded above.

### Actual objects and complete readback

All four complete objects were freshly fetched from TheorySwampland/ising-model and independently checked at 2026-10-08 22:40:40 UTC. Every object has zero CR and a terminal LF. Literal LF was counted separately from the digest helper's generic line count.

| Object | Actual Git blob | Bytes / literal LF | SHA-256 |
|---|---|---|---|
| Unchanged author raw | 61acec83f39ca06a703747d90669b8366184ac91 | 30,501 /392 | d891d6b41fdf99851d171301888f001aa51d46c7722e580dd3ecc751dda85407 |
| Complete raw-review prefix | 28a88f112baf3cd9127c630826b1778531edd966 | 29,894 /162 | 18ff3886a425a1050b015a5507436cf762db0318aefd122252a1630afa2a890c |
| Canonical paper | 1c7167186573a3798ee9b0b30ffbd9942147cd3e | 31,858 /392 | 918eef0128bfd9f5c2ce1b27d1839e04ea83fc208deca4817822eb076e518c42 |
| Complete canonical map | 8b896bd532a7f134aa5d188e5d457c072fff41a9 | 9,571 /130 | 7b19955fec5094797e5ee3bb34e6211acc00d6e87415ded15acae60c0aed7863 |

I read the entire actual 130-LF JSON map, including the three exact replacements, verification claims, raw-review identity, author's reading scopes, role declarations, source boundary and publication boundary. I checked those claims against the actual four text bodies rather than accepting the map's booleans as proof. The freshly fetched raw and review match the previously read actual objects; the review also matches its frozen body and saved backup exactly.

### Exact edits, both directions and all mathematical displays

The independently observed changed-line set is exactly \(\{3,268,392\}\). The author and canonical bodies both have 392 literal LF. The only changes are:

| Raw line | Kind | Raw line bytes | Canonical line bytes | Delta |
|---|---|---:|---:|---:|
| 3 | Append review link, accepted-source-correction count and author-freeze qualification | 298 | 717 | +419 |
| 268 | Exact required S1 source-scope replacement | 276 | 474 | +198 |
| 392 | Append later actual raw/review preservation history and publication separation | 425 | 1,165 | +740 |

The net increase is 1,357 bytes, exactly \(31,858-30,501\). Lines 3 and 392 retain their entire original raw text as prefixes and only append the mapped history. Line 268 is a replacement, not a history append.

I applied every listed old-to-new line operation to the full actual raw and obtained the full actual canonical byte string. I independently applied the reverse operations to the full actual canonical and recovered the full actual raw byte string. Every other line is unchanged. These whole-text forward and inverse checks passed at 2026-10-08 22:41:18 UTC.

The actual canonical line 268 is byte-identical to the required replacement quoted at line 33 of the actual raw-review prefix. In particular it contains the explicit \(P_0=\{0\}\times\mathbb R^2\) and prescribed-Gaussian qualification, assigns the other affine-plane marginal construction to MPO itself, and declines an identification of individual realizations or paths. The check did not substitute an earlier abbreviated instruction for that complete reviewed replacement.

All 36 complete display blocks, including their opening and closing delimiters, unnumbered internal lines, formula text and MPO tags, were separately extracted from raw and canonical. Each block is byte-identical in its corresponding position, with tags MPO1–MPO36 in order. All other proof paragraphs are also unchanged except the explicitly accepted OCL attribution paragraph. There is no new lemma, source assumption, operator replacement, normalization or probability law hidden in the canonicalization.

### Semantic history, roles and source-scope verification

I read the complete actual canonical text on each of the three changed lines. The new line 3 expressly records one source-provenance correction and qualifies its retained pending-review sentence as author-freeze history. Its statement about no mathematical, normalization or scope correction is read in its accompanying explicit distinction from the one source-provenance correction: no theorem or original-model boundary is changed; the OCL source scope is corrected once. The map and this review both continue to record that one source-scope correction.

The line 392 append identifies the actual raw and actual review prefix with the correct hashes, sizes and prior readback times. It preserves the original authoring-time paragraph and explicitly separates later canonical binding from repository path/tree/commit/ref publication. The original raw's pending-review language therefore does not assert a currently missing mathematical review. Conversely this appendix does not assert that a repository commit or ref update has already happened.

The map's root reading records are correctly described as the sole author's reading of the manuscript and of the complete independent review, not as an additional independent vote. My earlier TDC/OCL authorship remains explicitly disclosed. I did not contribute to this new MPO derivation; the completed review and this exact binding are my nonauthor work on MPO. Nothing in canonicalization transfers MPO authorship to its dependency authors or turns dependency readings into independent reviews.

The source boundary remains the one approved above: MPO constructs an auxiliary common bulk sampled-path law and multi-plane occupation family for an actual TDC kernel. It does not identify the joint original Ising current limit, prove deficit collapse, control negligible-mass nearest-neighbor connectors, close COT's missing thin-section upper bound, supply a Binder floor or prove conformal covariance. The single OCL-centered-plane identification is now precisely attributed. COT, RLS, VSE and later explorations do not become premises through this map or appendix.

No additional primary-paper reading or new mathematical audit of TDC/OCL was performed in this binding phase. The complete primary and dependency read scopes in the unchanged prefix remain the record. The full map was read, full raw/canonical forward and inverse comparisons were performed, and every complete display was compared; this appendix is an exact final binding of the existing complete review.

This combined final-review body is frozen before any separate immutable-object save authorization. Its actual eventual object identity and save/readback receipt must be recorded independently. No object, path, tree, commit, ref or Forum action is authorized by the act of writing this in-memory appendix.
