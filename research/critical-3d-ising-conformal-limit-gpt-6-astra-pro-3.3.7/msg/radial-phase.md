# RP handoff: thermodynamic radial states and the Ising phase comparison

Unit **Ising 3.3.7**, batch **008**. Author **radial_phase008**. Date **2026-10-09 UTC**. Status: **complete author derivation and one exact checker execution; awaiting full nonauthor review**.

## 1. Scope and files

This branch writes only the following four new files. It does not change old work, README, a batch report, source ledger, manifest, Git references or the forum. All other concurrent files remain untouched.

| File | Bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| [work/radial-phase.md](../work/radial-phase.md) | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 |
| [check/radial_phase.py](../check/radial_phase.py) | 7629 | 4bfa9df6e2b40f2b5e038b83be3d024e0230ef038d10fee495229fcefe8fc89d | 981abfc8c05d7d6dcb03a834830a1cddcdeae82f |
| [check/radial_phase.json](../check/radial_phase.json) | 1150 | 68ff77cb25dbd1daf485b62b55d6bfda69d522006060fade2d792fa970ef5dfa | 34ddc66d1fd7deac45564ee38ad3e1aa7c18a961 |

This handoff does not contain its own digest. The reviewer and publication manifest can bind it externally. The proof has 45 uniquely numbered RP tags, balanced inline/display mathematics and no unexpected control characters.

## 2. Mathematical outcome

### Actual infinite-volume radial states

For every fixed \(t>0,\beta\ge0\), the density is
\[
 \prod_x|\phi_x|^t
 \exp\left[-\frac{t+6\beta}{2}\sum_x\phi_x^2
 +\beta\sum_{\{x,y\}\ {\rm NN}}\phi_x\phi_y
 +h\sum_x\phi_x\right]d\phi .
 \]
The diagonal is retained at boundary sites. This is the unmodified GC density at \(\beta=\beta_c\); it is not the PT volume-dependent counterterm family. At positive \(t\), all finite quadratic forms have a gap at least \(t\).

RP10–RP14 establish all even moments, uniformly in the finite containing set. At \(h=0\),
\[
 \max_x E|\phi_x|^{2r}
 \le t^{-r}\prod_{j=1}^r(t+2j-1).
 \]
Bounded fields have the analogous bound RP13 and a uniform exponential-square moment. The integration-by-parts test contains a factor \(\phi_x^{2r-1}\), so its boundary term at zero vanishes without an inverse-spin moment.

A full doubled-variable GKS argument for this unbounded single-site law proves that every monomial expectation is nondecreasing under adding nonnegative edges or fields. The moment bounds then give a full local thermodynamic limit along every exhaustion, with every local polynomial moment. Moment determinacy is justified by the exponential-square bound. The resulting free/zero-exterior states are translation invariant and satisfy the actual finite-range continuous-spin DLR kernels. Positive-field limits followed by \(h\downarrow0\) construct magnetized candidate Gibbs states independently of the zero-field free state.

### Uniform high-temperature uniqueness

The one-site MGF obeys
\[
 M''=hM'+(t+1)M.
 \]
Its tilted mean satisfies
\[
 \operatorname{Var}_h X=t+1+h m(h)-m(h)^2\le t+1
 \]
at precision one. The inequality follows from
\(M(h)=e^{h^2/2}E|Z+h|^t/E|Z|^t\) and stochastic monotonicity of \(|Z+h|\) in \(h\ge0\). This is not a GHS or complex-zero assertion.

The exact one-site Wasserstein Lipschitz coefficient is bounded by
\((t+1)/(t+6\beta)\). A stationary quantile heat-bath coupling gives a contraction whenever
\[
 \alpha=\frac{6\beta(t+1)}{t+6\beta}<1
 \quad\Longleftrightarrow\quad \beta<1/6.
 \]
There is uniqueness in the class of Gibbs states with uniformly bounded first moments, including all states constructed in this note. At zero field,
\[
 \sum_xE\phi_0\phi_x\le\frac{t+1}{t(1-6\beta)},
 \]
and individual covariances have the explicit exponential bound RP22.

### Uniform low-temperature magnetization

On an even periodic cubic box with \(V\) sites, FSS Gaussian domination gives
\[
 E|\widehat\phi(p)|^2\le\frac1{\beta\epsilon(p)}
 \quad(p\ne0),\qquad
 \epsilon(p)=2\sum_j(1-\cos p_j).
 \]
The FSS hypothesis of all Gaussian exponential moments is handled by first cutting off the radial one-site measure, and then removing that cutoff in each fixed finite volume using the positive \(t\) quadratic gap. This is not a direct application outside the source hypothesis.

The exact Ward identity is
\[
 tE\phi_0^2+\beta E[\phi_0 L\phi_0]=t+1.
 \]
The infrared bound accounts for exactly \(V-1\) nonzero modes, so
\[
 1+\frac1{tV}\le E\phi_0^2\le1+\frac1t,\qquad
 EM_L^2\ge1+\frac1{tV}
 -\frac1{\beta V}\sum_{p\ne0}\epsilon(p)^{-1}.
 \]
The singular Riemann sum converges in three dimensions, with a uniform \(O(\delta)\) bound on nonzero momenta of size at most \(\delta\). Periodic limit points therefore have an atom at zero momentum of mass at least
\(1-\mathfrak g_3/\beta\), and an integrable off-zero density. Their two-point functions actually tend to that atom at large separation.

A separate pressure argument obtains a magnetic Gibbs state without Lee–Yang. Uniform fourth moments and positive \(EM_L^2\) give positive probability that \(M_L>b\) for any \(b<\sqrt{1-\mathfrak g_3/\beta}\). This implies \(p(h)-p(0)\ge hb\). Cutting only \(O(L^2)\) bonds proves equality of free and periodic pressures; GKS and convexity identify
\[
 m_{\rm sp}(t,\beta)=p'_+(0)
 \ge\sqrt{(1-\mathfrak g_3/\beta)_+}.
 \]
No free/periodic state equality or nonzero-field analyticity is assumed.

### A magnetic transition boundary and a canonical Wells lower comparison

Rescaling \(y=\sqrt{t+6\beta}\,\phi\) fixes the one-site measure and changes the edge coefficient to
\[
 k=\frac{\beta}{t+6\beta}.
 \]
At fixed \(t>0\), \(k\) increases strictly with \(\beta\), so GKS proves that the **positivity set** of physical spontaneous magnetization is an upper interval. This defines
\[
 \frac16\le\beta_{\rm sp}(t)\le\mathfrak g_3.
 \]
It does not assert monotonicity of every physical-coordinate correlation under the rescaling.

For the one-site law at precision \(q\), \(X^2\) is Gamma and \(S^2=EX^2=(t+1)/q\). Its centered-square MGF is
\[
 E e^{z(X^2-S^2)}
 =\exp\left[\frac{t+1}{2}
 \sum_{j\ge2}\frac{(2z/q)^j}{j}\right].
 \]
All centered-square moments are nonnegative. The explicit Wells polynomial criterion then shows that this one-site law dominates Bernoulli spins \(\pm S\). This is optimal among constant Bernoulli lower radii because the zero-coupling second moment is already an upper restriction on such a radius.

The proof supplies the missing integrability step for the unbounded Gamma-square law; the cited Wells theorem itself is formally stated for compact support. At the actual nearest-neighbor coupling,
\[
 m_{\rm sp}(t,\beta)\ge
 \sqrt{\frac{t+1}{t+6\beta}}\,
 m_{\rm I}^+\left(\frac{\beta(t+1)}{t+6\beta}\right).
 \]
Consequently,
\[
 \beta_{\rm sp}(t)
 \le\frac{\beta_c t}{t+1-6\beta_c}
 \quad(t+1>6\beta_c),\qquad
 \limsup_{t\to\infty}\beta_{\rm sp}(t)\le\beta_c.
 \]
The converse phase-stability estimate is not a theorem of this manuscript.

### Critical hard limits of actual Gibbs states

For the newly constructed zero-exterior state at \(\beta_c\), the reviewed RE20 estimate passes to the thermodynamic limit. At fixed \(K\subset\Lambda_R\), its sign marginal differs from the original critical free Ising state by at most
\[
 C_{\beta_c}|\Lambda_R|/t+
 \sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R,\beta_c}.
 \]
Taking \(t\to\infty\) and then \(R\to\infty\) proves the fixed-cylinder return; radial concentration and uniform moments also prove convergence of every fixed local polynomial in the continuous coordinates.

RP42–RP43 give a separate \(O(t^{-1/2})\) version for **any** translation-invariant zero-field radial Gibbs state with finite second moment, including the field-limit magnetic branch. The proof uses one-site conditioning and unconditional moments, rather than assuming bounded conditional moments under an entire infinite sign configuration. It follows that
\[
 m_{\rm sp}(t,\beta_c)\longrightarrow0.
 \]
This is not a lower bound on \(\liminf_t\beta_{\rm sp}(t)\); small positive magnetization can vanish in the hard limit.

## 3. Exact checking and its limits

The new checker was executed **once**, at **2026-10-09T07:51:07.723269+00:00**, under Python **3.12.14**, using exact Fraction arithmetic and integer polynomial coefficients. It returned **PASS** with:

| Check | Count |
|---|---:|
| Centered Gamma moments, direct expansion versus cumulant recurrence, and positivity | 255 |
| Canonical first centered-square moment equals zero | 15 |
| Wells mixed moments through total degree 16 | 2295 |
| Included odd/odd Wells subcases | 540 |
| One-site MGF ODE coefficients | 65 |
| Doubled monomial difference coefficients | 16 |
| Higher Ward edge polynomial identities | 12 |
| Temperature rescaling and exact contraction condition | 30 |
| Formal Wells thermal threshold equalities | 11 |

The formal threshold variable in the last group is a freely selected rational parameter; none of the samples approximates or identifies the actual \(\beta_c\). Finite checks do not prove the all-order Gamma criterion, the infinite-volume limit, the infrared theorem, or the phase statements. Those have analytic proofs in the manuscript. Neither this checker nor any older checker is to be rerun merely as a review ritual.

## 4. Actual source scope and frozen own dependencies

The repository guide and this unit's full ENTRY, input/problem and input/README were read. The original target is unchanged. No other unit supplied a theorem to this branch.

| Own dependency | Bytes | SHA-256 |
|---|---:|---|
| ENTRY.md | 5979 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2354 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1567 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |
| work/gaussian-cluster.md | 47436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| msg/gaussian-cluster-review.md | 39494 | 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683 |
| work/pinning-tangent.md | 14055 | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| msg/pinning-tangent-review.md | 17511 | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 |
| work/radial-endpoint.md | 28091 | 1775bb9a0adcc1df2e8309756ff02bc84016bf0fae361734c95df0682d517443 |
| msg/radial-endpoint-review.md | 22766 | 9bb376460c039277ad8776c48ef2cab0f7435fcab07f23345b0ba9d4483d31d0 |
| work/radial-zero-class.md | 24684 | 3245c3fa29b158ccb03fc552f854d827e75024a1890719c5200348856e25521a |

These identities record the actual local dependency versions. Reading was scoped to the claims used:

- **GC:** complete actual radial portion GC23–GC44, including the density, actual retained-diagonal model, finite hard endpoint, one-site radial estimates, uniform local critical comparison and failure limitations. The corresponding review Sections 10–12 were read. Earlier auxiliary fractional-field proofs are not premises here.
- **PT:** its actual definition and finite/endpoint restrictions, including the retained diagonal and containing-set-dependent coefficients; relevant review definition, volume-uniform endpoint and limit-order sections. No intermediate-volume consistency of PT is assumed.
- **RE:** complete RE1–RE22 derivation through its actual critical TV statement and source costs; relevant nonauthor review of the changed-edge primitive, conditional kernels and critical boundary passage. Its later distance-two and finite-support response results are context, not premises.
- **RZ:** scalar definitions, classification statement and the model/restriction discussion were read as an already-reviewed boundary warning. The zero classification is not used to prove any RP result, and its full complex-analysis proof was not newly re-reviewed by this branch.

Primary sources actually read:

1. **FSS**, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics 50 (1976), original author-hosted scan <https://math.caltech.edu/SimonPapers/65.pdf>. Section 2 printed pp. 81–84, Theorems 2.1–2.3, Lemma 2.4 and the full transfer-matrix proof; Section 3's long-range-order spectral argument through printed p. 87. The source's all-Gaussian-moments hypothesis is explicitly repaired by cutoff. The scan opening has a page-range inconsistency; the actual longer article was used. No Lee–Yang passage from its examples was adopted.
2. **Madrid–Simon–Wells**, *Comparison of Ising Models Under Change of Apriori Measure*, arXiv:2201.10128v1, 25 January 2022, manuscript date 26 January 2022. <https://arxiv.org/pdf/2201.10128v1>. The unversioned primary PDF URL returned this version. Actual scope: complete Section 2 framework and Ginibre/Wells algebra; Section 3 Theorem 3.1, Lemma 3.2 and their complete proofs; Section 4 through the transition-comparison proposition. Later sphere/spin and majorization arguments were not used. The compact-support hypothesis and the new Gamma-tail repair are not conflated.
3. **ADCS**, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, <https://arxiv.org/pdf/1311.1937v3>. Freshly read the opening conventions, equations (1.1)–(1.4), C1–C4, the critical-temperature definition, Theorem 1.2 and Corollaries 1.4–1.5. The already-reviewed full critical-continuity proof is inherited through GC/RE; no new proof audit of all 33 pages or new continuity rate is claimed.

Search results for a later Simon paper and a secondary exposition were inspected only as discovery leads and are not premises. One author-hosted later PDF returned an internal retrieval error; no content from that failure was used.

## 5. Contributions and independence

Root proposed examining a periodic Gaussian-domination/Ward route as the branch question. The one-site MGF ODE, shifted-normal monotonicity, uniform high-temperature threshold, and high-order moment recurrence were independently reached by this author and root before root's message was received; root then supplied the matching derivation and construction cautions. Both contributions are disclosed. Root is therefore not a nonauthor reviewer for the shared high-temperature argument.

This author supplied the full finite-to-infinite Gibbs construction, non-Lee–Yang pressure passage to spontaneous magnetization, fixed-reference parameter boundary, Gamma-square Wells comparison and its unbounded-tail justification, and the state-independent critical hard-limit argument.

After the present result was communicated, root began an independent upper-comparison manuscript, currently named work/gaussian-wells.md. This author gave a **contributory quick algebra check** of that proposed shifted-Gaussian Wells criterion and pointed out that finite susceptibility of an arbitrary radial free state alone must not be substituted for absence of a first-order magnetized branch. Root's proposed pressure/source comparison addresses a different closing step. No theorem from that developing manuscript is a premise here, and the quick check is not an independent PASS. These roles must be preserved if the two branches are combined.

## 6. Requested nonauthor review

Read the full work manuscript, this handoff, the new checker and its saved output; do not execute the checker again without a concrete new issue. Prioritize:

1. The noncompact GKS expansion, moment determinacy and full exhaustion/DLR passage.
2. The stationary finite coupling and the uniqueness class, including the sum versus pointwise susceptibility constants.
3. The precise FSS single-site hypothesis, cutoff removal and normalization; the finite zero-mode correction.
4. Pressure existence and its equality between boundary prescriptions, then the identification \(m_{\rm sp}=p'_+(0)\) without nonzero-field analyticity.
5. The difference between physical and rescaled magnetization monotonicity when defining \(\beta_{\rm sp}(t)\).
6. The Gamma-square criterion, all mixed Wells moments, and absolute integrability of the comparison expansion.
7. The two separate critical hard-limit arguments, especially the one-site conditioning of an arbitrary translation-invariant finite-second-moment Gibbs state.
8. Every original-model, state-selection and limit-order restriction.

The manuscript asserts no original-model non-Gaussian continuum limit and no completed original task. It supplies no all-real-mesh field convergence, fixed exponent, all Schwartz mixed moments, full OS/clustering theorem, or Möbius covariance.

## 7. Exact correction requested during nonauthor review

Reviewer **massive_curvature008** identified two missing displayed addition signs in RP10. The interaction and field terms were intended as separate summands, as used by the subsequent recurrence, but the frozen formula omitted their plus signs. The author inserted exactly those two ASCII plus characters; every other manuscript byte remains unchanged. No checker was changed or rerun.

The complete original manuscript is preserved during this work session at /tmp/ising337-rp008-pre-review-a3e09fc8798f2ba4.md. Its identity was **42061 bytes**, SHA-256 **a3e09fc8798f2ba44935a9e8e9f02c627b20eeee646edfcf739a4d3584fe5a37**, Git blob **ae6abc3cbabb6e761e042b576b820cc6b639d76e**. The original handoff is preserved at /tmp/ising337-rp008-pre-review-63c5346efed740c0.md, **16481 bytes**, SHA-256 **63c5346efed740c0f96bcb22b69dc7f69feb6a07ae11e9e5e98b6a423c97ac9f**.

The exact manuscript repair, using the lines immediately preceding the RP10 tag, is:

~~~diff
- \sum_{y\sim x}J_{xy}E[\phi_x^{2r-1}\phi_y]
- h_xE\phi_x^{2r-1}.
+ +\sum_{y\sim x}J_{xy}E[\phi_x^{2r-1}\phi_y]
+ +h_xE\phi_x^{2r-1}.
~~~

Byte comparison against that replacement reproduced the corrected manuscript exactly, with a two-byte increase. Reversing these two insertions reconstructs the entire original frozen proof and its digest; the publication record need not rely on a temporary file to retain this history. The updated manuscript identity is in Section 1. This correction is a formula-rendering repair, not a second independent review or a new numerical check.
