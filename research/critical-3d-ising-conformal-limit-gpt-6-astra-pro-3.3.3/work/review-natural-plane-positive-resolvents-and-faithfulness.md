# Complete independent review: natural-plane positive resolvents and faithfulness

> Batch 91 adoption: the complete frozen independent review is preserved exactly below. See the [adopted author text](natural-plane-positive-resolvents-and-faithfulness.md) and [source/adoption audit](../input/plane-recovery-and-markov-source-audit.md). Its conditional scope and author/reviewer roles are unchanged.

Reviewer: review_native_initial_cost, Unit Ising 3.3.3. Review date: 2026-10-08 UTC. This is the complete independent nonauthor mathematical review of PMF author v1, not a new review of all its ancestors.

**Verdict: PASS within the stated hypothetical same-SQ defect-zero branch. Required mathematical corrections: 0. Required source or scope corrections: 0.** The proof establishes positivity-preserving resolvents, a sub-Markov source transform, absence of the covariance nullspace and a densely defined Dirichlet form on the physical plane. It establishes neither locality nor microscopic hard-plane recovery. The original non-Gaussian conformal-limit problem remains open.

## 1. Exact reviewed objects and independent role

The new proof's sole author is this unit's coordinating root. Before its author freeze I had supplied an NKO source intake and a separate diagnosis of the remaining hard-plane information gap. I did not see or supply any PMF proof step. Root explicitly excluded my separate hard-plane Gaussian projection calculation from this proof's inputs. My first successful retrieval and independent identity computation of the complete four-object package was at 20:54:24 UTC; my full semantic reading of the new proof followed that retrieval. Root reports mathematical freeze 20:50:07, final freeze 20:51:14 and four-object readback 20:51:15. Those are attributed author events, not my own earlier actions.

A first retrieval attempt after receipt failed during my own missing-helper processing, before any proof text was retained or displayed. The functions memory had reset. I recovered my own pre-existing byte/hash helper from my independently frozen ZA review protocol and then retrieved the actual remote PMF objects anew. I do not assume an unpreserved draft, old function store, or filesystem copy survived. The author's embedded helper was read as metadata and was not executed.

All objects below are actual immutable Git blobs in TheorySwampland/ising-model. B is exact UTF-8 bytes; LF counts literal newline characters.

| Author logical file in plane-markov-faithfulness/ | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| natural-plane-positive-resolvents-and-faithfulness.md | 20566 / 236 | 43915661018bc51d8700e40d0cb16217ad154820277b212546722c201f250ac9 | df2dd36324900afe67e6b06d0b14d0ad3c5984b1 |
| source-identities.json | 7009 / 154 | 440cfa2318f13cac5a97ce441bab65ce5508d60cbf9fa615bb456a03bb15e3c0 | 3da6180fcd0a977e99a40e99dfac55afc95a6e9a |
| identity-protocol.json | 6758 / 82 | 533df1ccd7d60cdc883c6ab70b6109201205551d4e85ea295fe24cb5545f72ee | 3b53de79e907b8244bb7f9adfd1039dc3256043d |
| frozen-v1.json | 3316 / 61 | b71c82189bfdc1a400602823e592e46455b298714ea7d63bb5da5dd81300b632 | b1ffb453bfdecedad21d7c47089726e2b0108adf |

I actually read the entire 236-line main, the entire 154-line ledger, the entire 82-line protocol including its helper as text, and the entire 61-line freeze. The tag inventory contains PMF1 through PMF23 exactly once and in order. The proofs below cover all surrounding unnumbered arguments, not only these tags. The author's source readings and self-checks do not count as this review.

My prior authorship or collaboration on AV, NG, DO, LT and SMC, and prior independent reviews including GR and VPR, remain separate historical roles. No old author-side work is counted as an additional independent review. In particular this review is not a second nonauthor audit of NKO or CMG. Their authors and their actual independent reviewer retain their own credit.

## 2. Exact physical inputs: PMF1–PMF3

The branch is the original infinite-volume critical free zero-field nearest-neighbor Ising model on Z³, the complete Gaussian source and the already selected SQ radii. Source width being defined for every real R does not make the NKO compactness packet an all-real-scale theorem. Start with a hypothetical subsequence of these SQ radii on which the original fourth deficit tends to zero; then use NKO's one further kernel subsequence. There is no new probabilistic or geometric selector.

NKO supplies one actual full-space kernel κ and its plane restriction κ_P, the genuine Gaussian convolution b, its plane value b_P, the positive constants θ and v, and
\[
 K(x,y)=\theta^{-1}\sqrt{a(x)a(y)}\,\kappa_P(x-y),\qquad
 h(x)=(\theta v)^{-1/2}\sqrt{a(x)}\,b_P(x).
\]
Here a(x)=exp(−|x|²/2), K is compact positive self-adjoint of norm one, h is continuous and strictly positive everywhere, and h⊗h≤K in quadratic-form order. The plane singularity is bounded by C|x|^(−3/2) near zero and is locally integrable in dimension two. Nothing evaluates a singular diagonal value as a physical point covariance.

I reconstructed the used NKO proofs from its complete main: its all-coordinate additive gradient yields punctured local equicontinuity; its dimension-two near-diagonal and Gaussian-tail Schur bounds permit cutoff Hilbert–Schmidt approximation; this pays genuine operator-norm convergence on a common physical L² space. The exact cell isometry pays the factors R, and the Gaussian source convergence is strong in that space. Original spin Cauchy–Schwarz then gives the displayed rank-one domination. The proof does not replace a spatial multiplication operator by a block Gram matrix or infer inverse convergence from norm convergence.

For completeness, if Ke_j=λ_j e_j on (ker K)⊥, rank-one domination first gives h⊥ker K. For the finite test f_N=Σ_{j≤N}〈h,e_j〉λ_j^(−1)e_j, it gives S_N²≤S_N, where S_N=Σ_{j≤N}|〈h,e_j〉|²/λ_j. Thus S_N≤1. This proves h=K^(1/2)ξ with the minimal ξ⊥ker K and ||ξ||²≤1. It proves a square-root form-domain statement, not h∈Dom(K^(−1)).

NKO's actual law is the ordered full-Gaussian source-pair mixture, one sourced current and one independent vacuum current, and their complete marked positive-union component C. Its plane measure is the original sum of q_{G,R}(i)δ_{i/R} over C∩P. It is neither the single-current native component nor a collision-conditioned four-source law. Under the same δ→0 branch NKO identifies an actual finite positive limiting measure μ and the complete physical multiplication-potential functional PMF2 for every fixed nonnegative C_b test and every finite combination on the same subsequence.

This is precisely the substantive probability input. Positivity of covariance alone would not supply it. NKO's fixed-R full-source/infinite-volume passage and its subsequent occupation tightness and identification remain adopted theorem dependencies; this review does not recreate all their current-law ancestors. In PMF no new prelimit derivative, new full-space current coupling or exchange of outer-volume and strong-noise limits is introduced.

For constant g=t, spectral substitution gives
\[
 H(t)=1-\sum_j |\xi_j|^2\frac{t\lambda_j}{1+t\lambda_j}
     =p_0+\sum_j\frac{|\xi_j|^2}{1+t\lambda_j},\qquad p_0=1-\|\xi\|^2.
\]
This is a probability mixture of zero and exponential variables with means λ_j≤1. Consequently the actual limiting total mass Z has E Z^n=n!Σ_j|ξ_j|²λ_j^n≤n! for every positive integer n. These are limiting moments. PMF correctly does not infer uniform integrability or convergence of arbitrary high prelimit current moments. The zero atom is not removed.

## 3. Genuine multiplication derivatives: PMF5–PMF7

Put u_t=(I+tK)^(−1)h and R_t=K(I+tK)^(−1). These are bounded-operator expressions even in the presence of a nullspace. To check differentiability without a square-root derivative at g=0, write the subtracted term in H(g) as
\[
 B(g)=\langle h,M_g(I+KM_g)^{-1}h\rangle.
\]
The push-through identity makes this equal to the symmetric expression in PMF2. At a nonnegative bounded potential the required inverses exist; near tI a bounded perturbation gives a norm-convergent inverse expansion. At t=0 only the nonnegative one-sided directions are needed.

For φ,ψ∈C_c nonnegative, the first variation of B is 〈u_t,M_φu_t〉. Differentiating u in direction ψ at tI gives −R_t M_ψu_t. Self-adjointness of R_t therefore produces
\[
 -D_\varphi H(t)=\int\varphi u_t^2,\qquad
 D_\psi D_\varphi H(t)=2\langle\varphi u_t,R_t(\psi u_t)\rangle.
\]
The sign and factor two in PMF6 are correct. These directions are the physical multipliers allowed by NKO, with fixed finite sums still allowed. No simultaneous diagonalization or arbitrary block compression has occurred.

On the probability side, μ(φ)≤||φ||∞Z and similarly for ψ. The first two moments of Z just established justify differentiation at zero and at every finite t by dominated convergence. Thus the two expressions equal E[e^(−tZ)μ(φ)] and E[e^(−tZ)μ(φ)μ(ψ)]. In particular the second is nonnegative.

The measure ν_t(A)=E[e^(−tZ)μ(A)] is finite. Equality on all compact continuous nonnegative tests determines it as u_t²dx; at zero it is h²dx=m. Since Z is finite, e^(−TZ)>0 on every outcome. Hence ν_T(A)=0 exactly when μ(A)=0 almost surely, exactly when ν_0(A)=0. This proves equivalence ν_T∼ν_0 and the inequalities ν_0≥ν_t≥ν_T for 0≤t≤T. In particular u_T²>0 almost everywhere. This does not yet determine the sign of u_T, and the main correctly supplies an additional time-version argument.

## 4. One spatial null set for all times: PMF8–PMF11

The L²-valued curve u_t is continuously differentiable, with derivative −K(I+tK)^(−2)h. Because K is bounded and nonnegative, its derivative has a uniform L² bound on each compact time interval, so its squared L² norm is time-integrable. A jointly measurable representative of that derivative and Fubini give, for almost every x, a time-integrable derivative on every finite interval. The formula h(x)+∫_0^t dot u(x,r)dr defines an absolutely continuous time path there.

The Bochner fundamental theorem identifies this version with u_t in L² at each fixed t. For a fixed integer T, use the measure inequalities only at the countably many rational t∈[0,T] and at T. Remove the union of their exceptional spatial null sets and the Fubini exceptional set. On the remainder,
\[
 h(x)^2\ge u(x,t)^2\ge u(x,T)^2>0
\]
holds first at rational times and then at all times by continuity. The initial sign is positive, so a continuous path bounded away from zero cannot change it. Taking a countable intersection over integer T proves 0<u(x,t)≤h(x) simultaneously for every finite t. This establishes PMF9–PMF10 without the invalid inference from unrelated fixed-time almost-everywhere signs.

For fixed t, ν_t=u_t²dx is a finite Radon measure equivalent to dx. Multiplication by u_t is an isometry from L²(ν_t) onto L²(dx); the inverse map f↦f/u_t is well-defined almost everywhere and needs no bounded reciprocal. Nonnegative compact continuous functions are dense in the positive cone of L²(ν_t). Therefore φu_t with φ∈C_c nonnegative is dense in L²(dx)_+.

The bilinear inequality from PMF6 extends to all f,g≥0 in L² by boundedness of R_t. Self-duality of the positive cone gives R_tg≥0. This proves positivity preservation, distinct from the spectral nonnegativity originally assumed. It also proves the t=0 case. No kernel for R_t, pointwise inverse covariance, or spatial differentiability of u_t is assumed.

## 5. Source transform and the projection factor: PMF12–PMF15

The measure m=h²dx is finite, equivalent to Lebesgue measure and positive on each nonempty open set. The map U:f↦hf is unitary from all of L²(m) onto all of L²(dx). It is not necessary for 1/h to be bounded. In particular 1∈L²(m).

Spectral algebra yields tR_th=h−u_t, so
\[
 0\le tV_t1=1-u_t/h\le1,\qquad V_t=U^{-1}R_tU.
\]
Since U and its inverse preserve order, V_t preserves nonnegativity. This inequality implies that tV_t is an L∞ contraction; finite m means bounded functions are in L², and positivity bounds its absolute value by its action on constants. Spectrally it is also an L² contraction. Multiplication of the scalar resolvent functions verifies V_t−V_r=(r−t)V_tV_r, with precisely the sign in PMF13.

The spectral multipliers tλ/(1+tλ) converge to one for λ>0 and remain zero on ker K. Dominated convergence therefore gives Q=U^(−1)PU, where P projects onto (ker K)⊥. Limits in L² preserve the positive cone, so Q is positive, orthogonal and idempotent. Since h⊥ker K, Q1=1. Strict positivity of h by itself would not justify P=I; PMF explicitly avoids that shortcut.

I checked the characterization of Q as conditional expectation, including the unbounded fixed functions needed later. Positivity and Q1=1 applied to (f−c)² for countably many rational c imply Q(f²)≥(Qf)² for every bounded real f. If Qf=f, self-adjointness and Q1=1 make the integrals of the two sides equal, so Q(f²)=f². Polarization then proves that bounded fixed functions form an algebra containing the constants.

This algebra is closed under uniform limits and bounded monotone limits: these limits converge in L² since m is finite, and Q is bounded. The functional monotone-class argument identifies all bounded functions measurable for the sigma-algebra it generates. Conversely, for any L² fixed f the bounded fixed functions Q((-n)∨(f∧n)) converge in L² to f. They are bounded because Q is positive and unital. Consequently the entire range is exactly L² of the completed generated sub-sigma-algebra A_0. The orthogonal projection is conditional expectation onto A_0. This proves the unnumbered claim at PMF15 rather than importing a false characterization of arbitrary positive projections.

## 6. Actual far decay and row separation: PMF16–PMF20

CT3 is applied only to the restored original translation-invariant two-point function. Its short proof uses MMS averaging G(z)≤Cχ_n/n³ at n=|z|∞ and the sliding infrared susceptibility comparison χ_n/n²≤Cχ_m/m². With m=floor(R), m≥R/2 and χ_m≤e^(3/2)λ_R, this gives G(z)≤Cλ_R/[R²(1+|z|∞)] when |z|∞≥R and R is sufficiently large. No lower power for λ_R and no punctured-domain comparison is introduced here.

Multiplying by R³/λ_R at grid points tending to a fixed |x|∞≥2 gives C/|x|∞. NKO's locally uniform interpolant limit passes this bound to κ. Rounding changes only constants. Hence κ_P(y)→0 uniformly as |y|→∞. The weaker bounded far envelope of NKO alone would not prove this decay, and the CT input is essential to this particular separation argument.

Because K has norm one and the Gaussian weights are strictly positive, κ_P is nonzero as a nonnegative locally integrable function. Select a countable compact-test family uniformly dense on each support in a countable exhaustion. For f_j=ψ_j/√a, compact support ensures f_j∈L². Direct substitution in the kernel and in h verifies every constant in
\[
 J_j(x)=\frac{(Kf_j)(x)}{h(x)}
       =\sqrt{v/\theta}\,\frac{(\kappa_P*\psi_j)(x)}{b_P(x)}.
\]
Local integrability, the bounded far tail and compact smooth ψ_j make the convolution smooth. Continuity and strict positivity of b_P make J_j continuous everywhere. It is L²(m), since its norm there equals ||Kf_j||_2. Moreover Kf_j∈(ker K)⊥ by self-adjointness, so QJ_j=J_j.

If all J_j agree at x and x′, uniform compact-test density extends that equality to every smooth compact test; local integrability makes the row distributions continuous for this test norm. Write d=x′−x and c=b_P(x)/b_P(x′)>0. The resulting distributional translation relation is κ_P(z+d)=c^(−1)κ_P(z), hence the full integer relation in PMF19. This normalization is correct in both directions.

Choose a nonnegative compact smooth χ with I=∫κ_Pχ>0, possible because κ_P is nonzero and nonnegative. Far decay makes the integrals of κ_P(z+nd)χ(z) tend to zero for both n→+∞ and n→−∞ if d≠0. The exact translation relation makes these integrals c^(−n)I. No c>0 can make that quantity vanish in both directions. Thus d=0. The argument uses translated integrals and never evaluates the kernel at its exceptional diagonal.

The countable continuous family therefore separates every two spatial points. Its map J:R²→R^N is a continuous injection. For any closed F⊂R², its intersections with the closed integer balls are compact; their images are compact, hence closed in the Hausdorff countable product. Thus J(F) is a countable union of closed sets and F=J^(−1)(J(F)). It follows that the J_j generate the Borel sigma-algebra.

Each J_j is an A_0-measurable L² class. Since there are only countably many, a single null-set completion accommodates all their continuous versions. Every Borel set is then in the completed A_0. Since m∼dx and the original L² is the completed Borel L², Q=I. Conjugation gives P=I and ker K={0}. This is a proof on the full physical plane, not just on a selected finite set of averaged coordinates or a support subspace.

## 7. Dirichlet form, resolvent and source energy: PMF4 and PMF21–PMF23

With ker K now removed, K^(−1) is a positive self-adjoint operator on its dense spectral domain. Its unitary transform generates T_s=U^(−1)exp(−sK^(−1))U. The Euler factors [(n/s)V_(n/s)]^n have multiplier (1+s/(nλ))^(−n), converging to exp(−s/λ). The factors and their products preserve nonnegativity and the interval [0,1]. Strong L² convergence preserves those properties; spectral dominated convergence gives the semigroup law and strong continuity at zero on all of L²(m).

Thus this is a symmetric sub-Markov semigroup. Its resolvent at t>0 is indeed V_t: integrating exp(−ts)exp(−s/λ) over s≥0 gives λ/(1+tλ), not an incorrectly normalized covariance inverse. There is no claim of a transition density or a chosen pathwise process for the original current.

For the standard semigroup/form implication I directly read the author's primary lecture by Fabrice Baudoin, including its definitions, the finite-measure transition-kernel argument and the complete forward proof. Its setting includes the Borel plane and finite m used here. The associated spectral form is exactly ||K^(−1/2)hf||². A normal contraction decreases the finite-time difference-square term and killing term; their spectral limit yields the Dirichlet contraction inequality. Finite spectral sums are dense after faithfulness, and the weighted spectral norm proves closedness.

The forward implication just cited is a standard analytic dependency, not an additional Ising theorem. The proof has not established regularity, quasi-regularity, locality or strong locality of the form. My primary read does not attribute such properties to the lecture's theorem.

Finally h=K^(1/2)ξ pays 1∈D(E_h) and E_h(1)=||ξ||²=1−p_0. For f≥0 in the form domain, T_s1≤1 gives s^(−1)〈1−T_s1,f〉_m≥0. Spectral mixed convergence is justified by the form Cauchy–Schwarz bound, because both 1 and f have finite form energy. Taking s↓0 proves E_h(1,f)≥0. The source is a nonnegative functional on nonnegative finite-energy tests; PMF does not claim K^(−1)h∈L² or identify an L² killing-density vector.

## 8. Scope, limits and credit

All time arguments above are performed after NKO has identified one limiting κ and one actual limiting μ. Constant t is a continuum potential parameter in that fixed representation. Neither t→∞ in the projection argument nor s↓0 in the form argument interchanges a microscopic hard-plane limit with R→∞. The actual prelimit occupation law enters exactly through PMF2, with the same source and SQ choice.

Faithfulness means ker K={0}; it does not mean a spectral gap away from zero. Compact injective operators in this infinite-dimensional setting can have eigenvalues tending to zero. The proof neither controls the corresponding prelimit inverse-energy tails nor proves convergence of prelimit K_R^(−1/2)h_R norms.

Nor does faithfulness imply p_0=0. The latter equals 1−E_h(1) and remains a possible positive atom of the limiting plane occupation. Local Gaussian Markov sufficiency would require an additional relation between microscopic hard-plane information and the macroscopic trace. A Dirichlet form describing a Markov potential can be nonlocal. PMF correctly keeps these statements separate.

CMG already contains the finite positive-initial-potential sign mechanism, the finite h-transform and its locality warning. Its inverse-M criterion requires a fixed finite SPD matrix and cannot be applied to spatial block Gram compressions. PMF does not claim priority for this mechanism or use a finite criterion to evade its infinite-dimensional sign and nullspace work. NKO pays the physical continuous multiplication representation, norm compactness, actual source and positive measure. CT pays the far-tail input. This attribution is accurate at the actual source scopes below.

The preparation and refresh commits quoted by the author are historical provenance. I independently bound the five source paths at the preparation commit to their entire retrieved strings. I did not inspect the complete preparation tree, the later CAP proof, RLS, ICM/PFI or other pending directions for this review. Those are not premises. No absence of a source in a tree is being used as a priority claim.

## 9. Actual source reading and integrity scope

Every source below was freshly retrieved in full by immutable blob, independently hashed, and independently rebound through its exact repository path at commit 8d28306791611d3bb327ae53512d990663e1110c. A full fetch or hash is not the same as a full semantic read. At 20:56:03 UTC all five pinned path contents equaled their blob contents exactly.

| Label | Fresh semantic scope for this review | Previously retained own reading | Role |
|---|---|---|---|
| NKO | Complete 1–373 | Complete exact canonical 373 LF in the earlier bounded intake | Actual operator, source, same-SQ and occupation inputs; no new ancestor review vote |
| NKOR | 1–70 and 131–215 | Complete exact 300 LF at the earlier 20:21:09 intake | Gradient/hypothesis, actual-law and inverse-limit boundary cross-check; its PASS is not the proof |
| CMG | Complete 1–270, with the truncated first long return's tail reprinted | No prior full CMG reading claimed here | Attribution, finite mechanism and locality boundary |
| CMGR | 1–90 and 116–165 | No prior full CMGR reading claimed here | Exact finite sign/source normalization and fractional/locality scope; not a full fresh review read |
| CT | 1–110, including its whole CT3 proof | Earlier full canonical reading retained from my SMC source work | Only CT3 is the additional mathematical input |
| AGENTS | Complete 1–30 | Previously complete | Repository conventions; AGENTS2 not read |

The NKO complete source reading was split into 1–135, 136–285 and 286–373. A later combined output was truncated within CMG's tail, not within that NKO range; CMG 191–270 was explicitly printed again before this review was finalized. I do not count omitted truncated text as read. The fresh repository-source total in the five mathematical items is 1,048 distinct lines: 643 complete-main lines and 405 selected lines. This is not an assertion that every cited ancestor was reopened.

The precise B/LF/SHA-256/Git identities, pinned paths, old versus fresh ranges, and adopted roles are in this review's source-identities.json. Existing NKO/CMG/CT primary ancestry is inherited as the explicitly stated published dependencies, not advertised as my new reading of ADC, MMS, the fractional-process papers, or all original-current source constructions.

The only fresh external primary for PMF is Fabrice Baudoin, “Lecture 3. Markov semigroups and Dirichlet forms,” dated 2025-01-11, at https://fabricebaudoin.blog/2025/01/11/lecture-3-markov-semigroups-and-dirichlet-forms/ . The actual retrieval was turn704view0, 241 renderer lines. I read the mathematical portion 11–212, including the full used forward proof at 105–139 and its finite-measure kernel preparation; the reverse implication/Euler discussion was also read but is not needed as a further premise. The exact page/PDF byte identity was not computed. Only URL, version date, retrieval reference and actual read ranges are preserved in the public ledger; no long primary text is republished.

No shell, filesystem, contributor helper, graph enumeration, numerical experiment or mathematical checker was executed. My recovered independent metadata-only helper computes UTF-8 bytes, literal LF, SHA-256 and Git-blob SHA-1; its known vectors and exact source are separately recorded. Metadata checks do not certify the mathematics. This review and its three companion objects are new orphan blobs only. No repository path, tree, commit, ref, peer file, Forum post or frozen author text was modified.

The review accepts exactly PMF's conditional theorem and its stated open boundaries. Publication and any later source-overlap intake are separate acts; no later theorem has been inserted into the frozen proof.
