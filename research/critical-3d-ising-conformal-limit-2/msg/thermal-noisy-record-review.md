# Review of thermal energy in the noisy bulk record

Date: 2026-10-06. This is a fresh complete review of [thermal-noisy-record.md](thermal-noisy-record.md), equations (1)–(16), including the bounded-radius signed likelihood conclusion. The complete main note, [native energy theorem](native-energy-independence.md), and [bulk matched-Hessian theorem](bulk-hessian-control.md) were read. The final clarification placing the power inside the expectation in equation (13), and the explicit entrywise scope after (8), were checked before finalization.

**Verdict: pass.** The entire fixed-strength microscopic Gaussian record becomes uninformative about each finite energy vector in the claimed conditional-moment and expected Wasserstein senses. The proof retains the hypothetical Gaussian branch, the strict range \(1<p<3/2\), the original critical centering, and fixed profile and observation bounds. Neither joint total-variation independence nor a conclusion about the raw microscopic grid follows.

## Imported theorem scope

The energy inputs are supplied by the accepted [native energy theorem](native-energy-independence.md), specifically its compact exponential estimates (10)–(13), the weighted extension (24)–(29), and the actual signed thermal tilt section. They provide:

* A common two-sided exponential neighborhood for each finite vector of the permitted compact or decaying energy profiles.
* Every fixed negative exponential moment for a nonnegative profile, with uniform bounds for sufficiently large \(N\).
* The same spin-field limit and all fixed smeared spin moments after every fixed nonnegative weakening.

The decaying class has exponent \(m>3\). Its absolutely summable interaction is a bounded uniform limit of local interactions at each fixed \(N\). The accepted argument identifies its tilted free-exhaustion law by the exact Gibbs density. It does not take a deterministic microscopic tail estimate uniform in \(N\).

The [bulk matched-Hessian theorem](bulk-hessian-control.md), equations (1)–(6) and its score-and-coefficient argument, starts with a zero-field pair ferromagnet with hidden spins retained. It does not require translation invariance of the coupling array. Its inputs are the physical covariance envelope, common operator and cubic-trace budgets, and Gaussian positive-envelope moments. The native cooled states satisfy those inputs, as checked below. No theorem is being applied to an arbitrary tilted law merely because the original law has a Gaussian limit.

## Cooled covariance and its matrix norm

For a nonnegative profile and fixed weakening parameter, every altered coupling is eventually nonnegative and no larger than its critical value. Finite GKS, followed by free exhaustion, therefore gives (8): the covariance loss \(\Delta_N(x,y)\) is nonnegative entrywise and bounded above by \(G_c(x-y)\). This is not a Loewner comparison of the two spin covariance matrices.

Choose one nonnegative smooth envelope at least one on the full observation patch. Because all entries of \(\Delta_N\) are nonnegative, its normalized sum over that patch is bounded by the variance loss of this envelope. The native thermal theorem makes that variance loss tend to zero with the original field normalization. This proves (9), including its use of an actual cooled state and the unchanged observable.

For the record signal, the matrix difference has entries

\[
(K_{N,0}-K_{N,t})_{xy}
=a_{N,x}a_{N,y}\Delta_N(x,y).
\]

Its squared Hilbert–Schmidt norm is a sum of the squares of these entries. On \(|x-y|\le\varepsilon N\), the common amplitude bound and the critical power envelope give

\[
\sum_{|x-y|\le\varepsilon N}
a_{N,x}^2a_{N,y}^2\Delta_N(x,y)^2
\le C A^4\chi_N^{-2}N^3(\varepsilon N)^{3-2p}
=C A^4\varepsilon^{3-2p}
\]

for fixed \(\varepsilon\) and sufficiently large \(N\). The microscopic diagonal is included in this estimate. Away from the strip, \(\Delta_N^2\le G_c\Delta_N\) bounds the sum by

\[
C A^4\varepsilon^{-p}
\frac{1}{N^3\chi_N}\sum_{x,y\in I_N}\Delta_N(x,y),
\]

which tends to zero by (9). Sending \(N\) to infinity first and then \(\varepsilon\) to zero proves (10). The exponent \(3-2p>0\) is essential. The proof does not claim the same Hilbert–Schmidt comparison at the marginal endpoint.

## Complete output comparison

The cooled array remains a zero-field pair ferromagnet. Its physical signal covariance kernel is bounded by the original critical kernel by GKS, so the bulk-Hessian geometry and native score bounds hold with common constants. The native thermal theorem supplies all Gaussian positive-envelope moments of the cooled spin field. The two applications producing (11) are consequently valid for the actual original and cooled outputs, each with its own complete covariance-matched Gaussian.

The extension to arbitrary deterministic amplitudes in (4) is also justified by the proof. Pad missing coordinates with zero signal and independent Gaussian noise in a fixed containing box. The common amplitude bound preserves every physical covariance envelope and the associated Schur and cubic-trace estimates. At any fixed order, the weighted nonnegative Ising moment deficit is bounded by a constant depending on \(A\) and that order times the deficit for one fixed smooth positive envelope. This supplies the needed moment contraction even when the amplitudes have no limiting profile. No derivative of the amplitudes is used. Independent zero-signal coordinates can then be discarded without changing the comparison.

The Gaussian entropy estimate (12) does not require \(K_{N,0}-K_{N,t}\) to be positive semidefinite. Both \(R_{N,t}=I+K_{N,t}\) and \(R_{N,0}\) have eigenvalues between one and a common finite upper bound. Thus the relative covariance

\[
B_N=R_{N,0}^{-1/2}R_{N,t}R_{N,0}^{-1/2}
\]

has spectrum in a fixed compact subinterval of \((0,\infty)\). The Gaussian entropy is

\[
\frac12\operatorname{tr}(B_N-I-\log B_N)
\le C\|B_N-I\|_{\rm HS}^2
\le C\|K_{N,t}-K_{N,0}\|_{\rm HS}^2.
\]

Pinsker and the triangle inequality with (11) give total-variation convergence of the two actual output laws. The observation dimension is allowed to grow; all constants used here are dimension independent.

## Likelihood and limit order

At fixed \(N\), the noise law and channel coefficients are unchanged by the thermal perturbation. Conditioning the exact spin Gibbs density on the output therefore gives

\[
L_N(t)=\frac{dP_{N,t}^Y}{dP_c^Y}
=\frac{E_c[e^{-tE_N}\mid Y_N]}{E_ce^{-tE_N}}.
\]

For compact profiles this is a local Gibbs identity. For decaying profiles it follows by the fixed-\(N\) absolutely summable interaction limit described in the energy theorem. Outer free volume is taken before the scaling limit. Since the record has finitely many coordinates at each fixed \(N\), the observation identity passes through that same exhaustion. No nonlocal current event or grid-reconstruction limit is involved.

The output comparison proves \(\|L_N(t)-1\|_{L^1(P_c^Y)}\to0\). Critical centering makes the denominator at least one by Jensen. For every \(1\le s<\infty\), conditional Jensen and the all-strength negative energy estimate give

\[
E_{P_c^Y}[L_N(t)^s]
\le E_c e^{-stE_N}\le C_{s,t}.
\]

For any target finite \(q\), choose \(s>q\) and interpolate. This proves (7) in every finite \(L^q\). It uses cooling for the larger parameter \(st\), which remains eventually ferromagnetic for every fixed \(s,t\). The power in the final main equation (13) is explicitly inside the expectation, so the displayed inequality is the moment bound required by interpolation.

## Conditional polynomial moment

For a finite vector of nonnegative profiles, every fixed nonnegative parameter combination remains an allowed weakening profile. Multiplying the likelihood conclusion by its bounded normalizer proves (14) for that combination. This step retains the energy variables centered in the original critical law.

For a multiindex \(\boldsymbol d\), the finite-difference polynomial in exponentials is

\[
P_h(\mathbf u)=
\prod_j\left(\frac{1-e^{-hu_j}}h\right)^{d_j}.
\]

It is a finite linear combination of the exponentials already covered by (14), with fixed nonnegative parameters when \(h>0\) is fixed. Its approximation to \(\mathbf u^{\boldsymbol d}\) is uniform in \(L^q\) at error \(O(h)\). For example,

\[
\left|\frac{1-e^{-hu}}h-u\right|
\le\frac h2|u|^2e^{h|u|},
\qquad
\left|\frac{1-e^{-hu}}h\right|\le |u|e^{h|u|}.
\]

Expanding a product difference bounds the error by \(C h\) times a fixed polynomial in \(\sum_j|u_j|\) times \(e^{C h\sum_j|u_j|}\). The common exponential moment bounds its \(L^q\) norm uniformly once \(h\) is sufficiently small for the fixed degree and \(q\).

Apply (14) at this fixed \(h\), then use conditional \(L^q\) contraction for the approximation error and let \(h\) tend to zero after \(N\). This proves (5), without differentiating a pointwise convergence statement in the tilt parameter or requiring an unproved uniform derivative estimate.

Signed energy profiles are handled by adjoining each positive and negative part to the finite vector. Their profile bounds and decay class are unchanged up to fixed constants. The polynomial of the resulting differences is again a polynomial, so the extension uses only the nonnegative weakening argument. No heated covariance envelope is invoked.

## Signed likelihood radius

The additional signed statement has the necessary restriction \(q\|\boldsymbol\lambda\|_\infty<\eta\). Taylor polynomials of \(e^{\boldsymbol\lambda\cdot\mathbf u}\) converge uniformly on bounded sets, and their absolute values are bounded by \(e^{\|\boldsymbol\lambda\|_\infty\sum_j|u_j|}\). The strict exponential margin controls their \(L^q\) tails uniformly in \(N\). Thus the polynomial result and conditional contraction pass to this exponential.

Critical centering again bounds the normalizer below by one. The exact Gibbs density identifies the ratio with the actual mixed-sign thermal output likelihood. The coupling changes are eventually ferromagnetic because their common amplitude divided by \(\chi_N\) tends to zero. This proves the stated bounded-radius conclusion, not convergence in every \(L^q\) at one arbitrary fixed heating parameter.

## Conditional Wasserstein law

The probability argument in the main note was independently checked again as a finite-dimensional random-measure lemma. It remains valid with varying energy marginals and varying underlying record probability spaces.

Fix \(r\ge1\). Uniform moments of an order larger than \(r\) make the deterministic marginals precompact in \(\mathcal P_r\). They also make the laws of the random conditional measures tight there: sets with a bounded moment of any order strictly larger than \(r\) are compact in \(\mathcal P_r\), and the expectation of that conditional moment is its bounded unconditional value.

Along an extracted subsequence, let \(\mu_N\to\mu\) in \(\mathcal P_r\) and let the random measures \(\rho_N\) converge in law to \(\rho\). A monomial need not be continuous as a functional on \(\mathcal P_r\) when its degree is large. The main proof correctly uses truncation: uniformly bounded higher expected moments make the truncated-monomial error tend to zero in \(L^1\), uniformly in \(N\), both for the conditional and marginal measures. This permits each monomial to pass jointly in distribution. The vanishing conditional-moment defect then yields (15). Countability of the multiindices gives simultaneous almost-sure equality.

The exponential-integral functional is nonnegative and lower semicontinuous after increasing bounded truncation. Fatou or Portmanteau bounds its expectation under the limiting random measure by the common energy exponential bound. Hence \(\rho\) and \(\mu\) have an exponential neighborhood almost surely. Their moment generating functions determine them, and (15) forces \(\rho=\mu\) almost surely.

Continuity of Wasserstein distance on \(\mathcal P_r\) now gives convergence to zero in probability along the extracted subsequence. Equation (16) supplies uniform integrability: conditional Jensen bounds a moment of order \(1+\varepsilon\) of its right side by a higher unconditional energy moment. The expected \(r\)-th power therefore tends to zero. Applying this extraction argument to every subsequence proves (6) without a unique limiting energy marginal.

## Verification boundary

The reviewed conclusion concerns every coordinate of one bounded-region noisy record at a fixed natural amplitude bound, not merely finitely many smooth statistics of it. Its energy variable is a fixed finite vector of the specified bare-energy profiles. Conditional Wasserstein convergence does not imply joint total-variation independence, and no such inference appears in the main note.

The final variance corollary also passes. For a critically centered covered energy, (5) at degree one and \(q=2\) gives \(\|E_c(E_N\mid Y_N)\|_2\to0\), so the law of total variance yields \(E_c\operatorname{Var}_c(E_N\mid Y_N)=\operatorname{Var}_c(E_N)-o(1)\). Conditional expectation minimizes mean-square error among all estimators based on this record. A positive limiting lower variance therefore excludes \(L^2\) recovery from it. The comparison with suitable finite raw grids uses the accepted residual estimates in [thermal-grid-localization.md](thermal-grid-localization.md), its compact residual section and equation (19) for decaying profiles. That additional variance premise is explicit and is not established by either theorem.

The proof does not control diverging record strength, reconstruct the raw microscopic grid, make the energy marginal vanish, or rule out the Gaussian branch. No unrelated historical checker or external theorem search was needed. This review changed only its own file; the main author applied the noted expectation-power clarification.
