# Independent review of P63: selected physical anti-concentration and the full Gaussian probe

Reviewer: `/root/peer_audit_a`. Review date: 2026-10-12 UTC. Candidate authors: `/root` and `/root/peer_audit_b`.

## Decision and reviewer independence

**Final verdict: PASS for the corrected frozen P63 manuscript, SAC1–SAC19, at the scopes stated below.** The single required scope clarification identified in Section 1 has been made by the author, read and accepted by this reviewer. No equation, constant, proof argument or source premise required correction. No mathematical objection or required revision remains unresolved. The accepted final manuscript identity is recorded in Section 8.

The reviewer had no role in proposing, developing or author-checking this P63 candidate before receiving its frozen text. Earlier participation in P62 comprised source-contract checks, a failed light-fragment investigation, and a finite binary-channel numerical check. Those roles are disclosed inherited contact with older material, not development of P63 and not independent P62 votes. P62 is not used as a proof premise here. The author-side P63 findings were not treated as a substitute for reconstructing its arguments.

This review read the complete 210-LF candidate, its complete source manifest and author freeze, the adopted project-source passages, and the operative primary Lee–Yang statements. It checked every displayed equation, the precise physical density, source normalizers, endpoint conventions, limit order, selected-law symmetries, and the Gaussian observation sigma-fields. No mathematical program, simulation or numerical test was used for this review. Scripts verified source bytes, file identities and metadata only.

## 1. Frozen identity and the sole requested correction

The initial candidate at `/workspace/scratch/feb981e0eb0a/peer_audit_b/work/p63-selection-anti-concentration-and-global-probe.md` was verified before substantive review as:

| Item | Initial identity |
| --- | --- |
| Bytes | 13329 |
| LF | 210 |
| SHA256 | `f9e19fe446551264baa0cf3fddec593cf6eaf71911a73ae6ad652b23032a3865` |
| Git blob | `3e4e90c3aacb381bb33cc7bf4c1cfa8bc3ba69bc` |
| Source-manifest SHA256 | `e64caa72d9968474e752c00f1c87558dfbcf89cee0c186861a61a0e0a0edf43e` |

An exact reviewer snapshot of that initial manuscript is retained at `/workspace/scratch/feb981e0eb0a/p63-initial-author-freeze.md`.

The only mandatory request concerns the sentence immediately after SAC1 saying that the conclusions are equally valid on arbitrary finite pair ferromagnets. Its scope must explicitly be the density, anti-concentration and selected-second-moment conclusions of Sections 1–3. Section 4's displayed homogeneous Gaussian-profile application uses SSG31 on the translation-invariant infinite lattice; its fixed constant c_G is not a theorem on every arbitrary finite graph and source. The finite analogue of SSG28 with its actual A/V denominator remains valid, but that does not justify extending SAC18's c_G expression by a blanket sentence.

The reviewer reported this request without changing any manuscript. Root accepted it and asked the author to amend only that sentence and provide a new freeze. No mathematical change was requested. The author delivered the corrected freeze; the reviewer read the entire revised manuscript and independently compared it with the initial snapshot. Only the last sentence of manuscript line 17 changed. All remaining manuscript bytes and the source manifest are unchanged. The revised sentence explicitly confines the finite-graph extension to Sections 1–3 and retains Section 4's homogeneous infinite critical Gaussian source and SSG31 comparison. This closes the sole request. Section 8 records the exact final identity.

## 2. Sources actually read and verified

All five project sources are pinned to remote `TheorySwampland/ising-model` main `7ff512d8cf5a69fa91b8282a1420848d311578e8`. The reviewer recomputed their local byte counts, SHA256 hashes and Git blobs; every value matched the manifest. Independent GitHub-plugin GETs at that exact commit returned the same five Git blobs. A source's presence or unit label was not treated as a mathematical endorsement.

| Source | Exact Git blob | Actual adoption and review scope |
| --- | --- | --- |
| Own `work/lee-yang-fourth-defect-repair.md` | `bb854aa000696fafc27750f16fdf4bef8399287e` | Complete manuscript read. Reconstructed positive-source product and coefficient/transform bounds, equations (3)–(6), and the fixed summable-source passage. No endpoint multiscale conclusion is adopted. |
| Own `work/scalar-lee-yang-posterior-calibration.md` | `05345afe354b25b2191b98bc720da71940f64a6a` | Sections 1–2 and opening Section 3 inspected; only equations (5)–(7), the normalized Lee–Yang product and parameters, are used. The posterior asymptotic is not a premise. |
| Own `input/sources/endpoint-tightness-gaussian-alternative.json` | `e0cc77315cafb7f4cdabdf94afdbde6c9ccd24cd` | Complete provenance record read to locate ordinary weighted Lee–Yang and the repair boundary. Its endpoint, DCP and multiscale inputs are not adopted. |
| Ising 3.3.3 `work/selected-physical-spins-and-gaussian-observations.md` (SSG) | `b2be1b6e26c1d06df062bf8b198a75efac35821f` | Sections 1–4 and complete Sections 7–8 read. Directly checked SSG2–SSG11's original kernel and selected density, SSG25–SSG32's Gaussian probe and moment estimates, and the fixed-R countable-source/output passage. |
| Ising 3.3.3 `work/whole-pool-response-and-colored-fk-variance.md` (WPV) | `70955b7d265d7c08499f22e7b78818a1eb3715eb` | Complete Section 4 read. Reconstructed WPV12–WPV14's actual source marginal and improved rho second-moment ceiling. No positive pool response is imported. |

Here “own” means `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`; the Ising 3.3.3 prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`. The exact local source copies and URLs are also in the verified author manifest.

The reviewer directly opened [Newman–Wu, arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3), reading the first paragraph of Section 1, Definition 6, and Proposition 13 with its proof. The first supplies the nonnegative weighted pair-ferromagnetic Ising Lee–Yang property. The proposition gives the paired-zero product with a nonnegative Gaussian factor and the variance identity. These hypotheses fit the symmetric bounded source at each fixed R. This was an operative-source check, not a complete paper review; no XY, Villain, multiplicative-chaos or general weak-closure theorem is used.

The underlying CFK/CCS/FG original critical component and physical-sign contract had already been read by this reviewer at its canonical blobs, including the complete CFK proof and existing review. The present candidate uses that same SSG contract; it does not enlarge it or derive a new current-completion theorem.

## 3. Original law and selected-density audit: SAC1–SAC4

The source is the entire original nonnegative w_R, its variance is the original V_R, and U_R is the same physical product functional on spin pairs under whichever measure is explicitly named. The actual physical law P_R is not the independent replica law eta_R. Its generating ordered-pair prior, the independently sampled ordered target pair, pair-plus-vacuum integer currents, ordinary completion and original full-graph physical kernel are retained. Coincident marks contribute normally even when parity sources cancel.

The original current augmentation and its subsequent independent first-spin signs give the inherited colored-FK output density rho against the base law. Averaging only this unselected output over the spin-disintegration yields

    h_w = E_base[rho | sigma1,sigma2],
    dP_phys = h_w d(eta).

The improved constant in SAC2 was checked rather than inferred from CFK's older, looser constant. Under the base law the physical replicas are independent, and, conditionally on q,Omega,

    rho = E_base[(M1²+M2²)/(2V) | q,Omega].

Both conditional one-replica second moments equal the same sum of squared component masses. Conditional Jensen therefore gives

    E_base rho² ≤ [2 E_mu M⁴ + 2V²]/(4V²) = 2−delta.

A second application of conditional Jensen, now to h_w, gives its L² bound. No invalid projection comparison between two nonnested observation fields is needed.

For a bounded selector, disintegration on the actual physical output gives exactly

    E_P[j f(physical)]
      = integral f h_w E_P[j | physical] d(eta).

This proves SAC4 and 0≤g≤B h_w. The conditional expectation includes the original targets, original current record and original future; those factors are not integrated away inside a selected expectation. On a zero h_w fiber the product may be defined as zero. There is no density statement for the full integer-current record.

This part, and the second-moment payment, allow arbitrary dependence of j on the physical variables consistent with that bounded-density representation. They do not require selected physical replicas to be independent. Section 4 properly narrows to the original pre-color selector in order to preserve the two physical replica-flip symmetries and the independent appended noises. Also m_0>0 forces B>0, so the later constants never divide by zero.

**SAC1–SAC4 pass. The finite-scope sentence clarification above is completed and accepted.**

## 4. Lee–Yang implication and qualitative payment: SAC5–SAC8

For a fixed R, the spin sum is bounded by W_R. With a finite retained source support containing at least one positive weight, its variance has a common positive lower bound throughout the outer free-box exhaustion. The bounded source sums have a common exponential-type bound. Thus local spin convergence passes every moment and the transforms locally uniformly. Restoring the summable source uses its deterministic l1 tail; normalization by the convergent positive variance is harmless. Hurwitz preserves the required zero-free half-planes, with the nonzero value at the origin excluding the zero-function alternative.

The repair's unnormalized defect is d_4=3V²−E M⁴=2 delta V². Substituting z/sqrt(V) into its exact transform estimate gives

    |E exp(zX) − exp(z²/2)|
       ≤ (delta/12) |z|⁴ exp(|z|²/2).

Thus the coefficient and exponential in SAC5 are correct. The disputed literal ADC bound with a smaller actual lower Ising moment is not a premise. The older endpoint multiscale proof is unnecessary for this scalar step.

At each fixed imaginary z=it the error tends to zero on the same given delta→0 family. Characteristic-function convergence yields a standard Gaussian scalar limit. Independence under eta gives joint convergence of the two reference scalars. Their product's boundary at any fixed positive threshold has zero Gaussian-pair probability, and the product has no atom at zero. This proves precisely SAC6; it is not a field limit or a selected-law Gaussian theorem.

Cauchy–Schwarz in eta, combined with g≤B h_w, gives SAC7 with B sqrt(2). First choosing a fixed sufficiently small positive a and then moving along the given family indeed makes the selected mass of |U|≤a eventually at most m_0/2. No new subsequence, family existence, or intersection hypothesis is silently introduced.

For the quantitative route, logarithmic expansion of the normalized product gives

    b+sum a_l=1/2,
    kappa_4 = −12 sum a_l²,
    sum a_l²=delta/6.

This verifies SAC8's normalization and defect constant. Bounded nonconstant sources have b=0; retaining b≥0 is a valid enlargement encompassing the Gaussian endpoint. No independent-spin representation is inferred from individual product factors.

**SAC5–SAC8 pass.**

## 5. Explicit anti-concentration and constants: SAC9–SAC14

Since each a_l≤sqrt(delta/6), for |t|≤(6/delta)^(1/4) all factors 1−a_l t² are nonnegative. Finite products are bounded above by exp(−t² sum a_l); local uniform convergence passes the bound to the infinite product. With the Gaussian factor this is exactly exp(−t²/2), proving SAC9, including a possible zero factor at the cutoff. At delta=0 the product is the standard Gaussian transform and the infinite-cutoff convention is correct. Exact delta=0 need not occur for a nonconstant bounded finite-R Ising smear for that convention to be valid.

The Fejér normalization was recomputed directly: the Fourier transform of the triangular function gives

    (1/T) integral_(-T)^T (1−|t|/T) exp(itx) dt
      = 2(1−cos(Tx))/(T²x²)
      = [sin(Tx/2)/(Tx/2)]².

For T≤1/r and |x|≤r, the last quantity is at least 1/2; the elementary sine bound in the text is more than sufficient. Fubini is legitimate on the finite t interval since the integrand is bounded. Its nonnegative triangular weight and SAC9 yield

    P(|X|≤r) ≤ (2/T) integral_(-T)^T exp(−t²/2) dt
               ≤ 2 sqrt(2pi)/T.

This proves SAC10–SAC11 without assuming a density for X. In particular lattice atoms do not invalidate the argument. The endpoint r=0 is never divided by; the stated bound is for r>0 and is used at a strictly positive constant.

The set inclusion

    {|X1 X2|≤a} subset {|X1|≤sqrt(a)} union {|X2|≤sqrt(a)}

gives the factor 4 sqrt(2pi) in SAC12. Independence of the reference pair is already available; the union bound itself needs no further independence. Cauchy then contributes the outer square root and the factor B sqrt(2). A right side larger than one or larger than the selected mass is still a valid upper bound, so no truncation is required.

The constants in SAC13 were checked by direct substitution. For delta≤6 r_*^4 and a_*=r_*², the maximum in SAC12 equals r_*. Consequently

    4 sqrt(2pi) r_* = m_0²/(8B²),
    B sqrt(2) sqrt(4 sqrt(2pi) r_*) = m_0/2.

The selected mass outside the small ball is therefore at least m_R−m_0/2≥m_0/2. On that complement U²≥a_*², giving

    u_2 ≥ (m_0/2)a_*² = (m_0/2)r_*^4 = c_*.

The two squarings, the factor six in delta_*, and the factor one half in c_* are all correct. The result is fixed-scale and uniform over the entire allowed bounded-selector class. Its eventual consequence on a previously specified collapse family follows immediately. It does not prove that such a family or the required positive selected mass exists.

**SAC9–SAC14 pass.**

## 6. Actual full Gaussian probe and energy: SAC15–SAC19

The prescribed coefficient vector in SAC16 has squared l2 norm one. At each fixed R its signal and noise sums give exactly

    T_i = M_i/sqrt(A_R) + Z_i,
    A_R = lambda_R W_R/alpha_R,

where Z_1,Z_2 are independent standard Gaussians independent of the original physical pair and of the pre-color selection. The deterministic source tail controls the signal truncation, and the l2 coefficient tail controls the Gaussian truncation. Bounded j preserves the needed L² convergence. Thus the bounded tanh probe is measurable in the complete Gaussian-output sigma-field, without requiring the infinite noise sequence itself to be in l2.

The global flips were checked in the original kernel: first-sign reversal, together when appropriate with global q reversal, changes one physical replica while preserving the pre-color record, its density j and the augmentation eligibility. Hence E_P[jU]=0. Selection may still correlate strongly with both physical sums; only the specified global symmetries are used here.

The SSG lower-response proof was independently reconstructed. For h(t)=E tanh(t+Z), its derivative on |t|≤1 is at least P(|Z|≤1) sech²(2)=c_tanh. Integrating from zero and then using monotonicity outside this interval yields

    |E tanh(M/sqrt(A)+Z)| ≥ c_tanh |M|/sqrt(A+M²).

Conditional Gaussian averaging of the probe produces a nonnegative termwise integrand. Arithmetic–geometric mean followed by weighted Cauchy–Schwarz gives, under the actual finite selected measure,

    r ≥ c_tanh² u_2² / [(A/V)u_2+u_6].

This is not a substitution of reference moments for selected moments. The inherited ceilings follow by domination g≤B h_w, Cauchy in eta, and the fourth/eighth positive-source Wick bounds; the deliberately loose constants 3 sqrt(3)B and 3 sqrt(105)B are valid with the even stronger SAC2 density ceiling.

The Gaussian convolution comparison in SSG31 was read and recomputed. It uses translation invariance of the original critical G, positivity, and the entire lattice Gaussian weight; it yields V_R≥c_G W_R lambda_R for every real R≥1. It supplies A_R/V_R≤1/(c_G alpha_R) only in that specified setting. This is the reason for the sole scope clarification after SAC1.

Substituting u_2≥c_* in the numerator, and the valid upper bounds for u_2,u_6 in the denominator, yields

    r ≥ c_tanh² c_G c_*² alpha_R
         / [B(3 sqrt(3)+3 sqrt(105)c_G alpha_R)].

For 0<alpha_R≤alpha_0 this is SAC18 with exactly its displayed k_*. All constants stay positive and independent of R on the stipulated fixed-B, fixed-mass family. The explicit alpha_R factor remains when the strengths go to zero; no positive constant independent of such a vanishing strength is asserted.

Finally put a(Y)=E_(jP/m)[U|Y_all] and H(Y)=2F(Y)−1, so |H|≤1. The zero mean gives r=E_P[j a(Y)H(Y)]. Finite-measure Cauchy yields

    r² ≤ E_P[j a(Y)²] E_P[j H(Y)²]
        ≤ m E_P[j a(Y)²].

Therefore the unnormalized energy is at least r²/m, and m≤B gives the last bound k_*² alpha_R²/B. This verifies both the factor of m and the square in SAC19. The mass-zero case is outside SAC3's positive-mass hypothesis and is never normalized; alpha=0 is outside Section 4's divisions, with only a zero limiting lower bound indicated.

**SAC15–SAC19 pass for the full Gaussian field and original pre-color selector, at their stated homogeneous critical scope.**

## 7. Observation boundary, limit order and unproved original inputs

The full-field statistic includes every original Gaussian site with its nonzero deterministic coefficient. It is not shown to be measurable in sigma(beta,Y_(E_beta)^1,Y_(E_beta)^2). Conditional-prediction energy grows when information is enlarged; a lower bound using unavailable exterior coordinates cannot be pushed down to the actual random pool. Both sigma-fields embed in sigma(beta,Y_all), which gives the stated common enlargement and does not create the missing comparison.

The moment u_2 itself also bounds no conditional-prediction energy from below without an actual legal observation test. SAC14 therefore does not by itself solve the pool response problem. The manuscript correctly refuses to combine SAC19 with P62's different-observer upper bound to manufacture a contradiction. Its global positive signal is compatible with an ordinary Gaussian collapse family and does not measure a Binder or native surplus.

The required order is respected throughout: fix R and finite source/marks; use the original free-box current/component and spin constructions; restore the summable source and its actual original normalization; define the actual bounded selector on that completed law; pass the deterministic full Gaussian statistic by L² approximation; only then vary R on the specified family. No statement about growing observation sets is inferred merely from fixed-cylinder convergence. Nor does the argument require selectors to converge when source cutoffs move or discard an earlier-prefix Bayes factor.

The proof establishes no original delta-collapse family, no fixed positive retained mass, no positive random-pool J or pool energy, no unconditional Binder or colored-FK variance floor, and no O1–O5 conclusion. Those remain open. The bounded duplicate-search statements are correctly scoped as searches rather than global priority claims; the inherited Lee–Yang implication, SSG density/probe/moment estimates and elementary Fejér identity retain their prior status.

## 8. Final corrected freeze and acceptance

The corrected author manuscript at the same path was delivered with a freeze time of `2026-10-12T10:24:18.462409+00:00`. The reviewer read it completely, recomputed all identities, and checked its full diff against the retained initial snapshot. The unique changed sentence is precisely the requested finite/infinite scope clarification. No mathematical formula or proof changed.

| Item | Accepted final identity |
| --- | --- |
| Bytes | 13489 |
| LF | 210 |
| SHA256 | `12e403e93359adff1482ae77aebaa02be70049bb3cde5cd2549cffddf5d43086` |
| Git blob | `c55ae273517bff1f1f315d58bd376a4f898096c3` |
| Unchanged source-manifest SHA256 | `e64caa72d9968474e752c00f1c87558dfbcf89cee0c186861a61a0e0a0edf43e` |

The author freeze is `/workspace/scratch/feb981e0eb0a/peer_audit_b/p63-author-freeze.json`; its exact sentence diff is `/workspace/scratch/feb981e0eb0a/peer_audit_b/p63-scope-sentence-only.diff`. The reviewer independently reproduced that comparison, rather than accepting the author's diff as evidence on its own.

**PASS.** The finite-defect bounded-selection second-moment theorem and its properly scoped full-space Gaussian response/energy consequences are established by the displayed analytic proof and adopted sources. The original random-pool lower response and all original O1–O5 objectives remain unproved. The initial identity, sole requested correction, author response and final binding are retained above as review history. This is one complete noncontributor review of P63 and supplies no additional review vote on P62 or on the inherited sources.
