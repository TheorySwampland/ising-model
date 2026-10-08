# Independent review of source parity information transfer

Review date: 2026-10-08. This agent remained reserved and received no developmental details before the complete twenty-five-equation [source manuscript](parity-source-information-transfer.md) was declared ready. The complete saved proof was then read and independently reconstructed at SHA-256 `767be63e79e93cf15905c7660eda43ad12d223cae01b055e4314a621f6b4355b`, which was verified against the actual file. The reviewer did not help develop this source. Separate post-freeze scoped calculations checked the common-support/original-cooling argument and the source Fisher/Hölder/entropy/reconstruction argument.

The necessary accepted interfaces were inspected in the positive parity construction, the canonical local-score moment theorem, the vacuum information theorem, the spatial-score bound, and the initial-cooling Gronwall estimate. Their earlier proofs and verifiers were not rerun or counted as new work.

**Verdict: equations (1)–(25) pass.** No mathematical or scope correction is required. The source family remains the original parity-measurable positive lift, with its actual normalization and matching vacuum conditional kernel. Both directed source entropy gaps and both reconstruction entropies have the stated endpoint laws and constants. The logarithmic ceiling over the weak original cooling segment is justified without claiming a deficit-ratio limit or extending the result to the prescribed staircase.

## Source definition and conditional normalization

The fixed profiles and independent source sums keep \(X_R=[F_R(\Theta)+F_R(\Phi)]/2\) and \(A_R\) unchanged throughout the path. The accepted clock identity gives \(\mathbb V_uX_R=D_R(J_u)/(2A_R)\). The conditional Gram construction gives \(0\le P_u\le1\); hence \(\eta_u=\log(1/c_u)\ge0\) is the logarithm of the actual density ceiling.

For the finite field \(d\), \(B\) is bounded by \(4\|d\|_1\), and the actual four-copy vacuum tilt is \(e^{uB}/\mathbb V_0e^{uB}\). Taking its conditional expectation gives \(b_u\). Applying the same operation to the fixed \(X_R\) gives \(a_u\). Therefore every identity in (3) is exact:

\[
P_u=\frac{a_u}{b_u},\qquad
c_u=\frac{\mathbb E_{\pi_0}a_u}{\mathbb V_0e^{uB}},
\qquad
\mu_u^{\rm src}=\frac{a_u}{\mathbb E_{\pi_0}a_u}\pi_0,
\qquad
K_u=\frac{e^{uB}}{b_u}K_0.
\]

In particular, the full source lift disintegrates as \(\nu_u=\mu_u^{\rm src}K_u\). It is neither the signed unprojected insertion \(X_R\mathbb V_u/c_u\) nor a product of four independent source measures. Its conditional kernel is the vacuum kernel because the actual source density is parity-measurable.

## Common support and finite-to-canonical passage

The five positive Gram coefficients have logarithmic derivatives

\[
0,\quad4\coth4J,\quad4\coth2J,\quad
2\tanh2J,\quad2\coth2J.
\]

For \(J\in[\beta_c/2,\beta_c]\), all are nonnegative and at most \(4\coth\beta_c\). This verifies (4). The nonconstant coefficients remain strictly positive on this interval, while feature amplitudes are fixed by parity and the unchanged source profiles. Thus zero feature contributions remain zero and the set of positive contributions does not change.

For a signed field \(d=d_+-d_-\), integrating these derivative bounds separately on its positive and negative parts gives the two sides of (5) for every coefficient product. Positivity of the Gram sum passes the same two bounds to each source amplitude and its total normalization. At finite volume, division by the fixed vacuum amplitude at parameter zero gives exactly the conditional amplitude \(a_u\), so no parameter-dependent denominator has been omitted from this comparison.

The passage to the actual complete parity field is legitimate. Testing the finite inequalities against a finite-parity cylinder turns each term into the expectation of the bounded local spin function \(X_Re^{uB}\) times that cylinder. Fixed-scale local convergence passes these expectations. A monotone-class argument then gives the inequalities on the full parity sigma-field. Starting with rational parameter pairs gives a common null set. Conditional moments of bounded \(B\) define power series for \(a_u,b_u\), uniformly convergent on compact parameter sets, and continuity extends the inequalities simultaneously to every parameter. No convergence of finite-volume conditional kernels pointwise on the full parity field is assumed.

The inequalities show that \(a_u\) has common positive support and that its integral stays positive when the initial integral is positive. Therefore \(c_u>0\) throughout the path. Dividing the two-sided amplitude bound by the same bound for its integral gives

\[
e^{-C_\kappa|u-v|\|d\|_1}
\le\frac{d\mu_u^{\rm src}}{d\mu_v^{\rm src}}
\le e^{C_\kappa|u-v|\|d\|_1}.
\]

The constant is \(C_\kappa\), not an additional factor two: the interval width of the unnormalized logarithmic ratio is \(C_\kappa|u-v|(\|d_+\|_1+\|d_-\|_1)\). The conditional vacuum tilt is bounded above and below as well. Thus the full and observed source laws are mutually absolutely continuous on their respective common supports, their log-density derivatives are bounded at fixed support, and all subsequent Fisher quantities and entropies are finite. No infinite-minus-infinite entropy difference occurs.

## Actual source Fisher identity

Differentiating the disintegration \(\nu_u=\mu_u^{\rm src}K_u\) gives

\[
\dot L_u^{\rm src}
=\dot l_u^{\rm src}(p)+B-\mathbb E_{K_u}B.
\]

The last term has zero conditional mean under the actual source lift. It is therefore orthogonal to the observed score in \(L^2(\nu_u)\), proving (7) exactly. This step does not set the source-kernel score to zero: its parity-measurable contribution is present in both scores and cancels in their difference.

At the matching parameter, the local identity is \(Z_u=T_u+H_{d/m(u)^3}\). Because \(Z_u\) is parity-measurable,

\[
\mathbb E_{K_u}H_{d/m(u)^3}=Z_u-S_u^\pi,
\qquad
\operatorname{Var}_{K_u}H_{d/m(u)^3}=U_u.
\]

Conditional second-moment decomposition, averaged under \(\mu_u^{\rm src}\), yields (8) after using (7). The symbol \(S_u^\pi\) remains the vacuum parity score. It is not substituted for the observed source score, and no derivative of the background-dependent coefficients of \(Z_u\) is needed for this pointwise identity.

## Accepted moment and vacuum density input

The endpoint matrix in (9) is the same critical labelled-endpoint matrix used in the accepted spatial-score theorem, including repeated physical endpoint labels. Its norms are independent of the interpolation background and obey the stated \(\ell^{3/2}\) envelope.

The uniform bond-mean floor is \(m_- =\tanh(\beta_c/2)\). Conditional Jensen and the remainder bound at order \(2p\) give

\[
\|U_u\|_{L^p(\pi_u)}
\le\|H_{d/m(u)^3}\|_{2p}^2
\le16C_0^2m_-^{-6}p^4\|d\|_2^2,
\]

including every real \(p\ge1\). Thus (10) uses exactly the previously proved constant and range. Equation (11) is likewise the actual observed-vacuum density estimate, under \(\alpha|v-u|r<1\). Neither statement is silently reinterpreted as a source-density estimate.

## Optimized endpoint-source transport

The endpoint source ceiling has mean-one density \(\rho_v\le e^{\eta_v}\). For real \(p>1\),

\[
\|\rho_v\|_{p/(p-1)}\le e^{\eta_v/p},
\]

and the \(p=1\) endpoint follows from the direct ceiling. The first step of (13) therefore has the stated factor. For the second step,

\[
\|U_u\|_{L^p(\pi_v)}
\le\left\|\frac{d\pi_v}{d\pi_u}\right\|_{L^\alpha(\pi_u)}^{1/p}
\|U_u\|_{L^{p\beta_\alpha}(\pi_u)}.
\]

Thus the vacuum density cost, as well as the source cost, is divided by \(p\). Using (10) gives precisely

\[
C_U\beta_\alpha^4p^4
e^{[\eta_v+\Lambda_\alpha(\ell)]/p}\|d\|_2^2.
\]

Both \(\eta_v\) and \(\Lambda_\alpha(\ell)\) are nonnegative. Choosing \(p=1+\eta_v+\Lambda_\alpha(\ell)\) is permitted by the real-order estimate and bounds the exponential by \(e\), proving (14). At a matching parameter, no vacuum-density transport is needed, so the coefficient in (15) is \(eC_U\), without a \(\beta_\alpha^4\) factor. The resulting fourth power of the logarithmic ceiling is justified; it is not obtained by dropping an exponential likelihood factor without compensation.

## Directed source entropy gap

The conditional family remains the bounded exponential family \(K_u\), independently of which source marginal is used to average it. Its forward conditional KL has weight \(u-s\); its reverse conditional KL has weight \(t-u\), giving (16). Relative-entropy disintegration therefore gives the forward gap under \(\mu_t^{\rm src}\) and the reverse gap under \(\mu_s^{\rm src}\), exactly as in (18). Nonnegativity and bounded conditional quantities justify exchanging the parameter integral and expectation.

Integrating either weight gives \(\ell^2/2\). Substituting (14) and using \(\eta_*\) yields (19) with coefficient \(eC_U\beta_\alpha^4/2\). The full source entropies are not replaced by four times a single-copy entropy. The bounds are absolute information-loss statements and do not assert a relative information fraction without a separate lower bound.

## Both reconstruction directions

The law \(\widetilde\nu_t=\mu_t^{\rm src}K_0\) shares its parity marginal with \(\nu_t\). Hence forward reconstruction uses \(D(K_t\Vert K_0)\), averaged under \(\mu_t^{\rm src}\), and reverse reconstruction uses \(D(K_0\Vert K_t)\), averaged under that same endpoint source marginal. This proves both identities in (20). The second is correctly distinguished from \(\mathcal G_{\rm src}(0,t)\), which would instead average under \(\mu_0^{\rm src}\).

The common-support bounds and bounded physical tilt make \(\eta_{\max}\) finite at fixed perturbation support. Under \(\alpha r<1\), (14) is uniform for every reconstruction endpoint and every intermediate parameter. Integration yields the first line of (21). Pinsker with \(\mathrm{TV}=\tfrac12\|\cdot\|_1\) gives the coefficient \(\sqrt{eC_U}\beta_\alpha^2/2\) in its second line. The same \(K_0\) is used throughout, and it depends only on the vacuum baseline, not on the source profiles or unknown parameter.

## Weak initial segment of the original cooling

The family (22) uses the actual original window and physical path \(J(s)=\beta_c-s\mathbf1_{W_R}\). Its normalized parameter is \(\theta=s/s_R^{\rm w}\), with \(s_R^{\rm w}=\varepsilon R^{-2}\). For large \(R\), every coupling remains in the required interval. The tangent-coordinate conversion has derivative \(u_{\rm cool}'(s)=1/a(\beta_c-s)\), uniformly bounded on this weak interval, so \(u_{\rm cool}(s)\le Cs\).

The accepted Gronwall inequality bounds the actual loss \(L_R\), and the unchanged normalization gives \(\eta_R(s)=\eta_R(0)+L_R(u_{\rm cool}(s))\). This yields exactly (23):

\[
\eta_R(s)\le[\eta_R(0)+1]e^{CR^2u_{\rm cool}(s)}-1.
\]

Since \(R^2u_{\rm cool}(s)\le C\varepsilon\), the ceiling is uniformly \(O_\varepsilon(1+\log R)\) on the entire weak interval. This does not require or imply that the deficit ratio tends to one; the manuscript explicitly keeps the stronger \(uR^2\log R\to0\) stability condition separate.

The support and coefficient bounds give \(\|d\|_{3/2}\le C_W^{2/3}\varepsilon\) and \(\|d\|_2^2\le C_W\varepsilon^2/R\). Choosing \(\varepsilon\) as stated makes the \(\alpha=2\) endpoint-kernel denominator uniformly positive and bounds \(\Lambda_2(1)\). Substitution yields all three estimates in (25), uniformly in the normalized parameters. The Fisher estimate at physical parameter \(s\) gains the squared inverse factor \((s_R^{\rm w})^{-2}\), giving \(O(R^3(1+\log R)^4)\), while the entropy and total-variation endpoint statements are invariant under reparameterization. This prevents a small normalized-parameter score bound from being misread as a small physical thermal score bound.

The homogeneous critical vacuum baseline is common to every scale and source profile. One regular conditional version \(K_0\) is defined outside a single \(\pi_0\)-null set. Every endpoint source parity law is absolutely continuous with respect to \(\pi_0\), through its finite physical tilt and subsequent parity density. Consequently that same version serves all these laws without intersecting uncountably many family-dependent full-measure sets.

## Scope and provenance

The new result genuinely concerns the original positive source family; the accepted vacuum theorem alone did not give this conclusion. The additional work is the common-support justification, legitimate actual-source score cancellation, optimized source-ceiling composition, and correct reconstruction endpoint averaging. The earlier moment, vacuum-density, conditional-family, and Gronwall inputs remain credited as accepted dependencies.

The complete observation is discrete parity, not continuum parity white noise. The lift is not a new physical source Gibbs dynamics. The original physical staircase has a much larger endpoint than the weak segment used here and is not shown to have vanishing source information loss. No improved complete-response order, nonzero limiting information, or continuum fourth-amplitude lower bound is inferred. All these restrictions are preserved in the saved proof.

Only this new review file was written. No source, canonical, shared-navigation, peer file, verifier, numerical scan, or commit was changed by the reviewer.

## Canonical correspondence and pointer audit

The complete current [canonical proof](../work/parity-source-information-transfer.md) and [message source](parity-source-information-transfer.md) were both read after promotion and directly compared. **Canonical correspondence verdict: pass.** All twenty-five equation tags occur exactly once, in the original order. Every equation, proof paragraph, hypothesis, constant, internal reference, and mathematical scope qualification is retained. The only differences are seven destination-relative input-link adjustments, the relative review link, and the final source/canonical provenance paragraph. These links resolve to the same accepted statements and section anchors; the source's canonical backlink is correct. Development checks remain distinguished from this completed nonparticipating review.

In particular, the canonical copy preserves the common source support, actual \(D_R/(2A_R)\) normalization, and the optimized density cost divided by moment order. It retains the different endpoint source measures for the two entropy gaps and the same reconstructed endpoint source measure for both reconstruction directions. It also retains the small endpoint-kernel condition, the distinction between normalized-parameter and physical-parameter Fisher scales, the logarithmic ceiling rather than a deficit-ratio limit, and the unresolved gap to the prescribed staircase.

The exact current diffs of [the vacuum information theorem](../work/parity-thermal-information-transfer.md) and [the local-score theorem](../work/parity-local-score.md) were inspected. Each is exactly its committed text plus one new pointer paragraph; no existing equation or proof changes. **Both pointer verdicts: pass.** Their final added endpoint-law sentence correctly distinguishes source entropy gaps from the two reconstruction directions. Their \(\varepsilon R^{-2}\) physical interval, both reconstruction KL rates, total-variation rate, fixed critical vacuum kernel, unchanged source/window, and staircase exclusion agree with the twenty-five-equation theorem. The pointers identify this as a separate actual-source extension, preserving the scope of the older vacuum result.

For clarity about the shorthand in the preceding review, the coordinate derivative is explicitly

\[
u_{\rm cool}'(s)=\frac{2}{\sinh[2(\beta_c-s)]}.
\]

The expression \(1/a(\beta_c-s)\) used there means \(a(J)=\tanh J/[1-\tanh^2J]\). This is a notation clarification in the review, not a source correction or a new proof contribution; the source's bounded-derivative assertion and both parameter-scale conclusions are unchanged.

The inspected promotion versions have the following SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| Canonical source-information theorem | `d3fc618fc4ef28f003ae2b48b4d59e534f297c701676468fee8df0675044cf99` |
| Message source with canonical backlink | `63de00d2e211c030e24ae166d344fa6788ac162941aa7e091d3cd054712276d9` |
| Vacuum information theorem with final pointer | `c99900e8b1b2fba04ee4a01022face73f884df301fc7086d3d2286f43bf4e29d` |
| Local-score theorem with final pointer | `9e2752beb726a6d5ce01265c2e5cb6a6e085be0d6b911a8ccaf8fd484a5a4365` |

This audit appends to the original review without changing its 13,344-byte prefix, whose SHA-256 is `c23008629d5d333ca0fe8987d3e81b2ef17c417e27912ac1b6dad082797faa27`. No source, canonical, pointer, shared-navigation, or peer file was edited by the reviewer, and no commit was made. The canonical pending-audit sentence may now link this completed addendum.

### Final metadata confirmation

The canonical footer was read back after its pending sentence was replaced by the completed link to the correspondence and pointer audit above. The final canonical SHA-256 is `a70e70f18d36519a7846b812fa588168dd6bd063d8e7d631086648821143e00b`. This narrow metadata check required no full-proof or correspondence rerun. The complete preceding 16,903-byte review and audit prefix remains unchanged, with SHA-256 `af0f3271364d59bc01b49a10b2d588ec9e29eeef9e7f26b5604465e994845a69`; only this confirmation was appended.
