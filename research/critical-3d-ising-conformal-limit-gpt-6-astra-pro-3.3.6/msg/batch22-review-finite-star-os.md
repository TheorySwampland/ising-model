# Independent review of the finite-star OS bridge

Reviewer: /root/peer_survey_recent. Unit Ising 3.3.6. Review date: 2026-10-12 UTC.

## Verdict and exact reviewed version

**PASS for the stated finite-lattice OS theorems and their explicitly conditional scaling and closure consequences. No mandatory mathematical correction remains.** This is not approval of a non-Gaussian scaling limit, a virial-current construction, or conformal covariance.

The final reviewed manuscript is /workspace/scratch/99a2c69f634e/conformal-bridge-investigation/finite-star-os-bridge.md, SHA256:

**2055cfabafb780d9764bae8eaf0335f7c82ca77cf30b9ea5354db00f49b32be7**

I read the preceding frozen manuscript, including every displayed equation OS1--OS41 and all scope, source and formation paragraphs, in full. Its SHA256 was b7cd6f3c6bf7b188d847af3e07a6b978f3564117716f0c00f412c383e93d2be6, 25891 bytes and 409 LF. During review the author, on the coordinator's instruction, changed only the final source-ledger link target from source-ledger.md to ../input/batch22-os-source-ledger.md. I checked this exact replacement in the final bytes: undoing that single occurrence reproduces the original frozen SHA256. Thus the final full text has the same mathematics and other prose, with the reviewed publication-path correction.

The file source-hashes.json in this review directory binds the final manuscript, the complete source ledger and manifest, every local source snapshot and its canonical Git identity. Its SHA256 at review completion is:

**1ce15f802f1a7a21d4df34001eaacf3de362d4687baa65156df7d39d7be58da0**

I did not participate in the OS22 manuscript's development. The coordinator assigned the already frozen text. My TF22 authorship concerns a different homogeneous-field current argument and is not an author role in OS22. The author's and coordinator's arithmetic/source checks are not counted as this independent review. Only this review and its metadata were written by me; the author manuscript, source copies, repository and Forum were not modified.

## 1. Sources actually checked

The source ledger and source manifest were read in full. Every repository pin is 7ba29d5ef91d706ed84c3a845880e4b312dd9a67.

The nine saved source copies each contain exactly one appended final LF beyond the canonical repository text. Removing that one byte in memory reproduces every claimed Git blob. This is an explicitly verified copy convention; the files have not been silently treated as byte-identical canonical blobs. source-hashes.json records both local SHA256 values and canonical SHA256/Git values. In particular:

| Direct proof input | Canonical Git blob | Reviewer reading |
|---|---|---|
| P3310, virial-transfer.md | 2761dedb8b473de649439a063cc337978c26240a | Fresh full GitHub read at the immutable pin; complete proof and scope read. |
| P3310, bubble-from-spin-normalization.md | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f | Fresh full GitHub read; complete pair-count, dilation, split and normalization argument read. |
| P333, running-bilinear-vector-bound.md | e141aa172184d23739d2ef2db904cf4adc1120bb | Full saved manuscript read; broader running-bilinear scope and existing coefficient budget verified. |

For the manuscript's comparative scope, I also read the P335 energy note's opening and finite-source section, ED42's complete reflected-source passage, and final scope; P333's fixed-odd note's setup and Ward boundary; P333's virial audit's source-warning, tetrahedral witness and final obligations; and the three Defect notes' model/result paragraphs and the contact note's final normalization boundary. These are selected-section readings, not fresh independent full reviews of those larger works. None of their additional theorems is needed to prove the OS22 estimates. The distinctions in OS22 Section 7 are supported: the Defect quantities concern a signed straight-twist state and line normalization, while ED42 concerns specifically improved energy sources.

The primary papers were also opened directly, independently of their descriptions in the repository:

- [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): Sections 3.1--3.2, including the finite current normalization, switching and nonpositive fourth-Ursell identity (3.5)--(3.11), and Proposition 5.1's dimension-independent MMS statement. These support the zero-field bilinear correlation input and the spatial comparisons. No four-dimensional triviality theorem is imported into dimension three.
- [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): Section 1's Ising/free-volume convention, (1.1)--(1.3), the norm convention, footnote 1's two MMS comparisons and axis monotonicity, and (1.6)'s real-space upper bound for beta at most beta_c. This verifies the actual three-dimensional critical model and parameter range used in OS29--OS32.

I did not independently reread the original historical MMS, infrared, Lebowitz or OS reconstruction papers. Their general attribution is not being represented as direct new primary reading. No blanket repository-wide novelty claim or general scale-to-conformal theorem is approved.

## 2. Reflection form, support and exact null pairing: OS1--OS9

The native site- and bond-plane forms are legitimate on the strict positive-side cylinder algebra. For a site plane, conditioning on its spins makes the two strict halves independent with mirrored conditional laws, producing a squared conditional expectation. For a bond plane, expansion of each nonnegative crossing factor produces a sum of squared positive-side spin sums with nonnegative weights. A reflection-symmetric free-box exhaustion passes each fixed cylinder inequality to the prescribed free state. This reasoning does not require a continuum OS axiom or an unproved uniqueness assertion at arbitrary beta.

OS4 follows from ordinary Cauchy--Schwarz and reflection invariance. It controls an OS vector by its ordinary L2 norm, not conversely.

For OS6, the reflected test has support in the strict negative halfspace and therefore cannot contain x. Its product with g_x is measurable away from x. Conditioning with the exact one-site DLR law annihilates the pairing. The positive support of the complete residual allows F=E_x, proving its zero OS norm; the Hilbert-space Cauchy--Schwarz inequality then extends its zero pairing to the completion. No ordinary L2 bound on a general OS test vector is required.

The center condition is correct for both parity classes of kappa:

\[
x_j\ge\lfloor\kappa/2\rfloor+2
\quad\Longrightarrow\quad
x_j-1>\kappa/2.
\]

Consequently all seven star sites are strictly positive. A merely positive center would not be sufficient. The manuscript explicitly excludes crossing stars unless actual cancellation first proves positive support.

OS9 correctly prevents a stronger, invalid algebra-ideal conclusion:

\[
\mu[\sigma_x(\sigma_x-m_x)]
=\mu[1-m_x^2]\ge\operatorname{sech}^2(6\beta)>0.
\]

The equality uses the same DLR conditioning. Its nonzero vacuum pairing proves that multiplication by sigma_x need not preserve a null vector. This also keeps the zero-vacuum-vector versus zero-local-operator distinction intact.

## 3. Exact six-to-two algebra and attribution: OS10--OS15

I checked all six columns against P3310's exact equations (3.5) and (3.7), not merely its status label. P3310's alpha and gamma satisfy gamma=-t^3/[4(1+t^2)] and are nondegenerate for the stated fixed beta>0. Solving its first conditional column for B1 and substituting the other three columns gives exactly OS12.

For arbitrary finite signed coefficients, the total coefficient of E0 is

\[
\frac{2h_1}{t^2}
+\left(1+\frac2{t^2}\right)h_2
+\frac{4h_3}{t^2}
+\frac{4(1+t^2)}{t^3}h_5
=h_0-p.
\]

The other residual coefficients are h1, h2 and h3. Thus OS13 is an exact configuration identity with the correct signs; no residual from the B0 column is omitted. Each residual's factor after dividing by the center spin depends only on neighbors. OS15 now follows directly from the proved null-pairing lemma.

The six-multiplet classification, tetrahedral A3 identification and Meneses combination 8A0-2A1 are all explicitly credited to P3310. I verified those identities and their finite-star scope in the directly read source. OS22 adds the stated reflected-vector application; it does not recast the pre-existing mixed-spin theorem as a new theorem or enlarge the finite star to arbitrary support.

## 4. All fifteen bilinear families and source constants: OS16--OS27

The finite summation by parts has the correct translation signs:

\[
\sum_xp(x)[Q(x)-Q(x-e_i)]
=\sum_x[p(x)-p(x+e_i)]Q(x),
\]

and the diagonal version has e_i+epsilon e_j in the second source argument. Expanding the two epsilon terms gives d_i s_j, so summing both transverse directions gives B0 exactly. Every coefficient sums to zero, allowing each shape's own translation-invariant mean to be subtracted even when different shapes have different means.

There are three nearest-neighbor labels and 3 times 2 times 2 diagonal labels, hence fifteen. Some labels represent the same spin monomial; the proof keeps their cross-covariances and does not assume linear independence or orthogonality.

The new anchors stay in z0+Q_(R+1), because each source shift has infinity norm one. The endpoint support remains in the original positive stars. In the second diagonal term the source center is x+e_i+epsilon e_j, and the primitive endpoints relative to it are -epsilon e_j and -e_i. This checks the support of the individual terms after rewriting, not merely the anchor support.

For arbitrary repeated endpoints, OS23 is valid. With four distinct labels it is the finite zero-field fourth-Ursell inequality. With one shared label, the covariance reduces to G(v-s)-G(u-v)G(u-s), and with identical pairs to 1-G(u-v)^2. An internal repetition makes the pair constant. These cases satisfy the displayed bound and retain the nonnegative GKS lower bound.

For any two primitive labels, each argument in either cross product lies in Q_(2R+4): anchors differ by at most 2R+2, while endpoint-offset differences contribute at most two. For fixed x and each shifted argument, the y-to-argument map is injective. Applying 2uv<=u^2+v^2 gives at most one B_(2R+4) per product, hence two bubbles per pair of labels. All fifteen labels therefore give the stated row bound 30 B_(2R+4).

The covariance matrix is symmetric and entrywise nonnegative. For signed coefficients c, summing
2|c_r c_s|<=|c_r|^2+|c_s|^2 over all matrix entries proves the Schur estimate with that same row constant. This explicitly includes every sign and cross term.

For each i, its four diagonal coefficient differences satisfy

\[
\sum_{j\ne i,\epsilon}\|q_i-\tau_{e_i+\epsilon e_j}q_i\|_2^2
\le 8\|\nabla_iq_i\|_2^2+
4\sum_{j\ne i}\|\nabla_jq_i\|_2^2
\le8\mathscr D(q_i).
\]

The nearest-neighbor coefficient cost is bounded by mathscr D(p_i). These establish the 30 and 240 constants in OS17. The exact centering of D justifies using Var D after OS4.

I independently expanded the squared entries of the matrix. Its first row contributes
2+20t^-2+56t^-4+16t^-6 and its second contributes
2+10t^-2+4t^-4. Their sum is exactly
4+30t^-2+60t^-4+16t^-6. Applying this Frobenius bound separately to every source difference proves OS18.

Finally, the supremum in OS27 is exactly the Hilbert norm by the Riesz/Cauchy--Schwarz identity. There is no additional ordinary L2 or higher spin-moment condition on the normalized test state.

## 5. The one-bump estimate, its endpoints and normalization: OS28--OS38

The nonnegative bump hypothesis permits discarding all other terms from its spin second moment. Choosing a smaller interior cube leaves at least c a^-3 first points for every sufficiently small mesh, with all displacements in a cube of radius r/a still in the positive region. This proves the same-mesh susceptibility bound at r/a with the original b_a.

MMS then gives the fixed-radius dilation without a neighboring-mesh assumption. For integer R, all points outside Q_R have correlation at most G(Re1), while the c R^3 points in Q_floor(R/3) have correlation at least G(Re1). Thus G(Re1)<=C chi(R)/R^3, and the annulus to any fixed multiple of R contributes at most a fixed multiple of chi(R). Integer rounding changes only fixed constants. OS29 therefore holds even on arbitrarily sparse mesh sets.

The critical real-space infrared input gives

\[
B_R\le C H+C\chi(R)/H,\qquad1\le H\le R.
\]

The two endpoint branches in OS31 are necessary and correct. Since chi(R)>=1, H comparable to sqrt(chi(R)) is admissible when that square root does not exceed R. If it exceeds R, the direct infrared sum B_R<=C R already gives the desired bound. No condition b_a=o(a^2) is used in this step.

Consequently a B_(K/a)<=C a^(5/2)/|b_a|. For the sampled dimension-two source, one source difference has size O(a^2), while only O(a^-3) anchors contribute. Hence its Dirichlet energy is O(a K_a^2). Combining this with OS17 gives OS36 with the stated powers.

For b_a=c_Phi a^(3-Delta_sigma), the square-root bound has exponent
5/4-(3-Delta_sigma)/2=(2Delta_sigma-1)/4. It is strictly positive in the stated interval. The manuscript correctly keeps bounded variance at that normalization as an unproved actual-model hypothesis. It also correctly distinguishes the same-sequence conclusion from the stronger full-mesh MMS bound. The quoted improved rates below and at Delta_sigma=3/4 follow from the squared-correlation shell sum.

An arbitrarily large coefficient in the kernel of M_beta contributes only an exact null residual at every fixed mesh. Thus the effective two-coefficient budget, rather than raw coefficient size, is the appropriate one for this finite-sector OS statement. This does not imply an operator equality or pay a contact-sensitive Ward calculation.

Two nonblocking precision notes:

1. b_a is read as a real nonzero spin normalization, as in the directly cited P3310 hypothesis and the manuscript's term “spin variance.” Writing b_a in R minus {0} explicitly would exclude an unintended complex-square interpretation; no complex-normalization extension is being approved.
2. The explanatory smooth-sampling example following OS41 is read in the precise form of OS33--OS35: at fixed approximation index, sampled continuum source profiles have a common compact support and uniform C1 control on the stated test set. Merely being smooth separately at every mesh, with unbounded derivatives, would not supply OS39. The explicit OS39 hypothesis and Theorem 4 do not rely on such an unsupported inference.

These clarify the existing domain and referenced sampling estimate; they are not new assumptions inserted into the main closure theorem or reasons to withhold the stated verdict.

## 6. Two-limit closure and continuum boundary: OS39--OS41

The sufficient closure package keeps three distinct requirements: actual construction of W_a with the intended role, vanishing transformed finite-star source budget at each fixed n, and approximation in the same reflected norm with the prescribed order of limits. None is replaced by an operator-spectrum assertion.

For every fixed n, OS17 and OS39 make
sup_h ||S_(a,n)(h)||_theta_a tend to zero. The triangle inequality yields

\[
\limsup_{a\to0}\sup_h\|W_a(h)\|_{\theta_a}
\le
\limsup_{a\to0}\sup_h
\|W_a(h)-S_{a,n}(h)\|_{\theta_a}.
\]

Sending n to infinity uses exactly OS40. Constants may depend on n, because n is fixed before taking the mesh limit. The proof neither swaps these limits nor presumes a common continuum Hilbert-space embedding. Taking the supremum over normalized OS test vectors adds no requirement beyond this norm estimate.

The one-bump and sampling hypotheses can pay OS39 in their displayed class. They do not prove OS40, construct W_a, or identify its Ward normalization. The manuscript states all three exclusions explicitly. Its final discussion also correctly requires reconstruction, domain/locality and separating-vacuum input before a vanishing vacuum-to-state vector can be turned into a local operator identity. The elementary nonideal calculation in OS9 makes that boundary concrete.

## 7. Final assessment

The exact added statement OS15 and its finite signed-source normalized-state control OS17/OS27 are supported by the stated proofs and source inputs. The conditional scaling consequence OS36 and uniform closure implication OS41 also follow with their recorded assumptions and limits. The source attributions preserve the pre-existing P3310 algebra and normalization bridge, the broader P333 ordinary bilinear results, and the different P335/Defect settings.

No numerical calculation, new finite enumeration or empirical fit was needed in this review. Python was used only to bind file bytes and verify the single publication-link edit and the source-copy LF convention. The conclusion does not depend on either the author's or another unit's review label.

The original fixed-power, full-mesh, all-Schwartz-moment non-Gaussian conformal-limit problem remains open. In particular the one-bump target-normalization bound, the actual virial representation/approximation and the remaining Ward/reconstruction steps have not been established by OS22.
