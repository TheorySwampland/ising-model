# Non-author review of the original four-source contact intake and finite softening extension

Ising 3.3.1. Reviewer: survey_stress. Date: 2026-10-08. **Verdict: PASS for SH1–SH9 at the stated scope, after the explicit unit-rate correction.** I did not author or edit this manuscript or any of its six peer source files. I read the complete revised intake and its manifest, all three pinned peer authors and all three accompanying reviews, and independently reconstructed the finite extension and the applicable source arguments. This is an analytic, non-author review with precise inherited-input boundaries, not formal verification or a new whole-primary audit.

The reviewed author is [intake-revised.md](intake-revised.md), 16,192 bytes /142 LF lines, SHA256 `cbdcd81e940d55a5e1dcfaa6ced086363abca97907f09995cab6b3afb3894f21`, Git blob `aee3e91854d26260b7ac2df382debf17875692c6`. Its manifest is [intake-revised.json](intake-revised.json), 8,507 bytes, SHA256 `bc04b12759a605bcc9c163a1423546c1ecbd764f5b55c98f391a27fd3ce82e8b`, Git blob `e75ab16c9ff256367865e954e9d89ea75dba9161`.

The preserved first frozen manuscript is 15,796 bytes, SHA256 `fa1ea18149403eb7a4a41285b97b528c73a8ba2bed10fe0cbd8130acc53b5f6e`, blob `79b1865a1cb82326ce1b71a437fee093c2a89473`. Its SH6 formula already had the correct arbitrary-rate dependence, but the following degree-six numerical specialization needed the explicit condition \(a_e=1\). I requested that correction. The final version adds precisely that restriction and a revision paragraph. I verified that all displayed formulas and all ten recorded source identities remain unchanged. The earlier manuscript and manifest remain intact; this review binds the revised bytes, rather than silently treating the old rate-unqualified sentence as valid.

## Sources actually read

All six complete peer files are at fixed commit `b444987a37356be98330f050861fc3360ba8e2fd` in `research/critical-3d-ising-conformal-limit-defect/`. I verified the cached UTF-8 bytes against the exact source metadata and Git blob identities. The author manifest supplies their immutable repository URLs and SHA256 values; the adjacent review JSON duplicates the exact bindings.

| Peer text | Git blob | Fresh reading |
|---|---|---|
| `work/fourth-monotone-response.md` | `d715a0670b031678c8984c19cf26a380f169b272` | Complete author, including subsequent contact and endpoint notices |
| `msg/fourth-monotone-response-review.md` | `a3fbc6553d7e94894a0852894e30c7a751a875ce` | Complete review; original proof audit and later integration scope distinguished |
| `msg/fourth-monotone-contact.md` | `ca1625997626e82dc570c00cac89561ab52135e0` | Complete author |
| `msg/fourth-monotone-contact-review.md` | `176baae5f046d0df6823474e7df66c652a2f7b33` | Complete review and exact author binding |
| `msg/critical-shell-response.md` | `ce794cdae9c20196f4f56812df3559f6cec69fa8` | Complete author, all finite calibrations and capped-staircase statement |
| `msg/critical-shell-response-review.md` | `3e35c35a5318ecba6070e7e07b4cc6d9725d6b74` | Complete review and exact author binding |

For the underlying definitions I also freshly reopened the earlier pinned `current-separator-clearing.md` through its component/activity, one-pair loss and clearing-transform definitions; the whole fixed 96 `collision-component-escape.md`; and the whole fixed 96 `signed-energy-product.md`. The component activity is at 3fe blob `aa8d9f4caf4349f450b03bfb9bfb9c35d4ba8be3`; the fixed 96 escape and clock texts are blobs `f76cef0f4037a4142e454224f67ac4aa6533d1be` and `4b31d0e121b4678328a042b8ca4518afc62bb4b0`. These are exact prior plugin caches, not claims that a newer peer file has the same bytes. I previously authored the bounded 96 intake; this review does not recast that old intake as a new non-author audit of my own work. The source arguments were checked directly for the uses below. The four inherited own source bindings in the new manifest were independently matched to their immutable 29b0 commit bytes; that byte check does not enlarge their prior primary-reading scope.

I independently reopened the primary Duminil-Copin–Tassion January 20, 2018 sharpness statement, its Ising setup and Theorem 2.1(3), and Camia–Garban–Newman Theorem 3.6. The former applies to finite-range homogeneous subcritical correlations and gives a positive exponential rate; the latter states the finite pair-ferromagnetic GHS inequality with nonuniform nonnegative fields and arbitrary marked vertices. This checks the statements and their applicability here, not either entire historical proof. The prior critical uniqueness, pointwise lower and infrared inputs retain their already qualified source boundaries. No new numerical evidence is used.

## SH1–SH2: shell geometry, normalization and response location

A finite cubical cover can contain the first compact support in its interior while missing the other three. Disconnected or surrounding supports do not invalidate this construction: compact pairwise disjoint sets have positive separation, and the cover can be chosen inside a sufficiently small neighborhood of the first. The cover has finitely many faces, so the boundary-layer vertex count is \(O(R^2)\). The chosen positive shell width includes every edge touching a local ball of radius proportional to \(R\), including its crossing edges, while missing all source supports.

Pinning exterior neighbors to plus produces fields on the inner boundary of the ball, with at most \(O(R^2)\) nonzero entries and uniformly bounded magnitudes. GHS makes the center magnetization concave along their common nonnegative scaling. Its zero-field value vanishes, so the endpoint magnetization is bounded by the field-weighted free covariance sum. Homogeneous subcritical decay gives \(CR^2e^{-\gamma Rm(s)}\). Conditioning FK only outside the edges touching the ball leaves all those crossing edges random with the softened coupling. Full wiring dominates the induced exterior partition, giving the same plus-boundary bound. The \(O(R^2)\) union bound over the separating boundary therefore costs exactly another \(R^2\), not an uncontrolled critical exterior probability.

The fourth-deficit normalization retains all four source sums. The switching upper bound is \(2C_{12}(s)C_{34}(0)\). The critical source-star lower bound retains \(G(x_3,x_4)\) and bounds only the other two legs by \(cR^{-2}\); its sum is \(cR^{-4}A_1A_2C_{34}(0)\). Cancelling these unchanged factors gives the second \(R^4\) and hence the \(R^8\) prefactor in SH1. No variance replacement, common-source substitution or reweighting of profiles occurs. The arbitrary common positive \(b_R\) cancels. The infinite-state lower bound is applied after exhaustion at fixed \(R\), not at arbitrary free boundaries.

The staircase is a valid diagonal over actual homogeneous masses. Every fixed integer eventually qualifies, the threshold decreases for large real \(R\), and its integer cap increases. It follows that \(s_R\downarrow0\), with the displayed \(R^{-4}\) relative deficit. At fixed \(R\), the finite normalized local tilt identifies the modified unique state; its bounded finite-support derivatives commute with free-box exhaustion. Integrating its derivative proves SH2. The mean derivative is supplied somewhere on the softened interval. This neither locates it at the critical endpoint nor bounds the original amplitude from below at its continuum scale.

## SH3–SH5: exact activity, exterior factors and conditional magnitudes

The finite connected activity used here has the precise form
\[
 a_J(K)=2\sum_{x_1,\ldots,x_4\in K}\prod_{i=1}^4w_i(x_i)
 \sum_{\substack{\partial n_1=x_1\triangle\cdots\triangle x_4,
                  \ \partial n_2=\varnothing\\
                  \operatorname{supp}(n_1+n_2)\text{ connected on }K}}
 \prod_e\frac{J_e^{n_{1,e}+n_{2,e}}}{n_{1,e}!n_{2,e}!}.
\]
Both currents live on the induced graph on \(K\). Every marked physical location remains in the connected component even when repeated labels cancel modulo two. The switching representation preserves the component set, not a claim about equality of colored records. Factoring every other complete component gives
\[
 Q_J=\sum_Ka_J(K)\frac{Z_{J,G\setminus K}^2}{Z_{J,G}^2},
 \qquad
 \nu_J(K)=\frac{a_J(K)Z_{J,G\setminus K}^2}{Q_J Z_{J,G}^2}.
\]
The normalizer is the actual mixed fourth deficit. It is not a pair variance or an unconditioned augmented-current normalization. Source tuples and their four weights are fixed throughout all coupling changes.

The final SH5 hypotheses correctly require a finite free zero-field pair model, finite nonnegative couplings, \(Q_J>0\), and positive \(J_e\) on the changed edges with \(0\le h_e<J_e\). Zero unchanged couplings cause no division by zero. The intrinsic support of any positive record is preserved under this strict softening. For the original conditional intrinsic law,
\[
 \frac{a_{J-h}(K)}{a_J(K)}
 =E_{J,K}^{\rm int}\exp\left(-\sum_{e\in W:e\subset K}\kappa_eT_e\right),
 \qquad T_e=n_{1,e}+n_{2,e}.
\]
The full comparison also contains
\[
 R_K(t)=\frac{[Z_{J-th,G\setminus K}/Z_{J,G\setminus K}]^2}
              {[Z_{J-th,G}/Z_{J,G}]^2}.
\]
Its logarithmic derivative is \(2\sum_eh_e[G_{J-th,G}(e)-1_{e\subset G\setminus K}G_{J-th,G\setminus K}(e)]\ge0\). This uses domain GKS on positive couplings; the normalized current convention removes any isolated-spin factors. Since \(R_K(0)=1\), dropping this quotient gives a lower bound on the softened ratio, exactly as in SH3 and SH5.

Given the source tuple, active union edge set and both color parities on every edge, the remaining magnitude constraints factor edgewise. For an active even/even edge its partition weight is \(\cosh^2J_e-1=\sinh^2J_e\), not \(\cosh^2J_e\). The odd/odd weight is also \(\sinh^2J_e\). Logarithmic differentiation times \(J_e\) gives mean total magnitude \(2J_e\coth J_e\) in either case. The mixed parity weight is \(\sinh J_e\cosh J_e\), whose mean \(J_e(\coth J_e+\tanh J_e)\) is no larger. Inactive edges contribute zero. Nonnegative averaging over the remaining finite records and the four source labels preserves this uniform bound.

Apply convex Jensen to the whole nonnegative weighted sum \(\sum_e\kappa_eT_e\). This yields the first SH5 expectation with every induced changed edge counted, even if inactive in a particular record. No assumed positive association or factorization of connectivity events is needed. The vertex cost \(\sum_{z\in K}v_z\) counts an internal changed edge twice and a boundary-crossing changed edge once. The latter terms are nonnegative. Thus the vertex cost is at least the internal cost, and exponentiation reverses that cost inequality in exactly the direction of the second SH5 bound.

For uniform \(J_e=\beta_c\), each induced window edge has two endpoints in \(K\cap V(W_R)\), and degree six gives at most \(3N_R\) such edges. This proves the constant \(A_c=6\beta_c\coth\beta_c\) in SH3. The resulting tail, mean, and smaller-rate clock transform in SH4 follow from the decreasing exponential and its convex Jensen bound. The final clock rescaling uses concavity of \(x^{t/\log R}\) for fixed \(t>0\) and sufficiently large \(R\). It is an avoidance statement for the original critical component set, not a new infinite colored-current construction.

## SH6: differentiation has the response-upper-bound direction

Set \(h_e=t a_e\), where \(a_e\ge0\) is supported on positive-coupling edges, and restrict \(t\ge0\) to a sufficiently small interval. The original law \(\nu_J\) on the right of SH5 is fixed during differentiation. The derivative of the left ratio at zero is
\[
 -\sum_ea_e\partial_{J_e}\log Q_J,
\]
whereas the derivative of the first right expectation is
\[
 -E_{\nu_J}\sum_{e\subset K}2a_e\coth J_e.
\]
Both functions are one at zero. Their one-sided derivative inequality therefore gives the upper bound in SH6. The lower sign comes separately from the already established zero-field fourth-clock monotonicity. Neither sign is being inferred from unproved higher-order Ursell monotonicity.

As a direct finite algebra cross-check, differentiating the exact activity/partition identity before either estimate gives
\[
 \sum_ea_e\partial_{J_e}\log Q_J
 =E_{\nu_J}E_{J,K}^{\rm int}\sum_{e\subset K}\frac{a_e}{J_e}T_e
 -2\sum_ea_e\left[G_{J,G}(e)
       -E_{\nu_J}1_{e\subset G\setminus K}G_{J,G\setminus K}(e)\right].
\]
The bracketed exterior contribution is nonnegative and is subtracted. Discarding it and bounding the conditional magnitudes recovers exactly SH6. This confirms both the derivative sign and the partition correction without changing laws. It does not provide a response lower bound from a lower occupation estimate.

The numerical specialization \(6\coth(\beta_c)E N_R\) requires unit softening rates \(a_e=1\) on the window. For general rates a valid crude specialization has an extra \(\max_e a_e\). The revised manuscript now explicitly imposes the unit-rate condition, resolving the only correction needed after its first freeze.

At each fixed \(R\), the known four-profile critical component-set laws converge in total variation. The SH5 right observables involve a fixed finite edge set and are bounded, and the derivative observable in SH6 is bounded by a fixed finite sum. Spin-moment ratios and their derivatives pass by the bounded normalized local tilt. One may either pass SH6 directly or first pass SH5 for small \(t\) and then differentiate its bounded limiting expression. No uniformity as the window or \(R\) grows is used. The final manuscript correctly restricts this extension to the four profiles covered by the established component-set passage.

## SH7–SH9: the auxiliary coefficient laws and the retained cost

I independently expanded the deleted-edge spin factor to obtain the source-free polynomial \(H\). Its nonnegative coefficients are GKS expectations of the boundary of an edge subset. The clock edge identity is exact at all four permitted angles. Expanding products of its cosine characters preserves nonnegative coefficients and expectations, including repeated charges. The numerator therefore has the stated nonnegative coefficients while retaining four independently summed source coordinates. The two replicas produce the denominator \(H^2\); no signed spin-energy conditional Bernoulli measure is substituted.

Normalizing coefficients gives finite laws \(X,Y\). In logarithmic tangent cooling,
\[
 L=\tau(EY-2EX)+2B_W-B_P,
 \qquad EY-2EX=\sum_e\frac{t_e}{1-t_e^2}\partial_{J_e}\log Q.
\]
The sign follows from \(dJ_e(e^{-\tau})/d\tau=-t_e/(1-t_e^2)\) at zero. Each centered transform is nonnegative. Directly writing the cooled probabilities proves \(B=D(\pi_0\Vert\pi_\tau)\), with this orientation. Dropping \(B_P\) and using fourth monotonicity gives the positive-part lower estimate in SH7 and SH9. These auxiliary laws are different from the collision-component law and from the spin laws themselves.

For the multivariate cavity polynomial, \(t_e\partial_{t_e}\log H=E I_e\). Removing the separate \(\cosh J_e\) factor gives \(p_e=a_e(G_e-t_e)\). Distinct logarithmic derivatives then give \(a_ea_f\operatorname{Cov}(\sigma_e,\sigma_f)\); the diagonal is \(p_e(1-p_e)\). The off-diagonal sum is ordered, as required. The positive-background specialization of the signed energy comparison bounds it by two critical crossing products, each decaying as the inverse square of the edge separation. For each edge the shell contains \(O(r^2)\) edges at distance \(r\), so the inner sum is \(O(R)\). Multiplying by \(O(R^3)\) shell edges gives \(CR^4\). Integrating the variance twice gives the factor one-half in SH8; it cancels against the coefficient two in the endpoint loss bound.

The tangent parameter \(\tau(s)=\log[\tanh\beta_c/\tanh(\beta_c-s)]\) is not the current multiplicity parameter \(\kappa(s)\). Its derivative is the reciprocal of \(\sinh(\beta_c-s)\cosh(\beta_c-s)\), giving \(\tau(s)\ge s/a_c\). For the exact published cap \(n_R\le R\), the selected allowance \(CR^4\tau_R^2\) is at least a positive constant times \(R^2\). It eventually exceeds the guaranteed logarithmic loss in the displayed substituted certificate. This proves only that this particular certificate is zero. An upper allowance becoming too large does not prove that the exact vacuum cost is large, that the exact loss is small, or that the actual endpoint response is bounded above or vanishes.

The finite curvature checks are consistent. Two hubs with two leaves each have \(Q=2c\tanh^2J\); a subdivided one-versus-three star has \(Q=2c\tanh J\), supplying the opposite signs of ordinary curvature. For the three-edge alternate square path I differentiated with its direct-edge tangent held fixed. Only after differentiation setting them equal yields the displayed polynomial \(2-5v-2v^2-5v^3+2v^4\); it decreases on \([0,1/4]\) and equals \(71/128\) at the endpoint. For the last four-cycle, its two adjacent pairings and opposite pairing give \(Q=8ct^4/(1+t^4)^2\) directly. Deleting the cycle gives \(H=1+t_0^4z^4\) and constant \(Y=4\), so \(B_P=0\) and the transport attains equality. Its \(-32p_\tau(1-p_\tau)\) logarithmic curvature rules out removal or any universal reduction of the coefficient two. None of these finite examples is asserted to disprove a positive actual critical-model response.

## Scope of the accepted result

The intake faithfully adopts an original four-source, deficit-normalized contact lower tail and a thermal path of large relative loss. SH5–SH6 add the stated coordinate-dependent finite comparison and its correctly directed response bound. The two component expectations, the independent clearing clocks, the cavity coefficient laws, and the ordinary-fold same-past allocation law remain distinct throughout. A physical thermal shell is not an allocation boundary, and a current union component is not a native odd component.

The proof supplies neither a lower bound on the prescribed normalized fourth amplitude nor the additional estimate linking this law to positive ordinary-fold Gamma. The actual critical endpoint lower estimate still needs sufficiently controlled loss minus vacuum cost. The native capacity route additionally needs its own component-law and energy estimates. O1–O5 remain open.

I did not run any numerical scan, old checker or artifact gate; I did not modify the author, peer or repository files. This review's byte checks cover the stated final manuscript/manifest, preserved original pair, six peer caches and four inherited source bindings. They are provenance checks, not replacements for the analytic reconstruction above. No full original GHS/sharpness proof, whole unit history, later remote contact theorem, or unpublished candidate is newly certified here.
