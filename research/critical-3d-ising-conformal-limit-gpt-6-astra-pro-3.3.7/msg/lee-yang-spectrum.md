# Lee–Yang quadratic-tilt handoff

**Unit:** Ising 3.3.7. **Batch:** 009. **Author:** lee_yang009.  
**Date:** 2026-10-09 UTC. **Author freeze:** the identities below bind the complete manuscript and the one-run exact check; full independent review is pending at this freeze.  
**Files:** [proof](../work/lee-yang-spectrum.md), [checker](../check/lee_yang_spectrum.py), [saved result](../check/lee_yang_spectrum.json).

## 1. Main theorem

For an actual positive-source Ising variable \(X\) standardized in its **original** law, put
\[
\frac{dP_s}{dP_0}=\frac{e^{sX^2/2}}{E_0e^{sX^2/2}},
\qquad V_s=E_sX^2,\qquad D_s=3-E_sX^4/V_s^2,\qquad
r_0=\sqrt{D_0/3}.
\]
For \(0<D_0\leq4/3\),
\[
D_s\geq
\frac{D_0}
{\left[1-s(1-r_0)(1-3r_0/2)\right]^2},
\qquad 0\leq s\leq1.
\]
For every \(D_0\in(0,2]\), \(D_s\geq\min\{D_0,4/3\}\); for \(s<1\), \(D_s\leq D_0/(1-s)^2\). Hence
\[
\boxed{
D_1\geq
\min\left\{\frac43,\frac{12}{(5-\sqrt{3D_0})^2}\right\}
\geq\frac{12}{25}.}
\]

This is a uniform non-Gaussian floor **created by the altered rank-one Ising interaction**. The coupling is \(J_{xy}(s)=J_{xy}+s w_xw_y/v\), with unordered \(x<y\), original variance \(v=E_0(\sum w_x\sigma_x)^2\), and the constant diagonal discarded. No floor is proved for the original \(D_0\).

The lower bound is pointwise sharp in the actual Lee–Yang comparison class defined in proof Section 2: symmetric variance-one probability laws with \(H_{1+\epsilon}<\infty\) for some \(\epsilon>0\) and the Lee–Yang property for every quadratic tilt on \(0\leq s\leq1\). The old own-unit Gaussian-polynomial density
\[
f_p(x)=\varphi_{1-p}(x)
\left[1-\frac{p}{2(1-p)}+\frac{px^2}{2(1-p)^2}\right],
\qquad0<p\leq2/3,
\]
belongs to that class and attains the lower bound at every \(s\). At \(s=1\), its deficit is \(12/(5-3p)^2\to12/25\). A realization of this density by finite Ising graphs or the original cubic model has not been established. Sharpness is not claimed in those narrower classes.

## 2. Proof route that must be checked

1. The current standardized Lee–Yang zero masses satisfy
   \[
   D_s=3P_{2,s},\qquad
   \kappa_{6,s}/V_s^3=30P_{3,s},\qquad
   P_{2,s}^2\leq P_{3,s}\leq P_{2,s}^{3/2}.
   \]
   The first bound uses \(\sum p_j\leq1\), including possible Gaussian mass. The second uses \(p_j\leq\sqrt{P_2}\). No differentiability of labeled zeros is assumed.
2. Moment differentiation along the fixed original normalization gives
   \[
   V_s'=V_s^2(1-D_s/2),\qquad
   D_s'=V_s(2D_s+D_s^2-15P_{3,s}).
   \]
   The coefficient \(15\) and current variance \(V_s\) are important.
3. Set \(\alpha_s=1/V_s\), \(r_s=\sqrt{D_s/3}\),
   \(b(r)=(1-r)(1-3r/2)\), \(c(r)=1-3r^2/2\). Then
   \[
   \alpha_s'=-c(r_s),\qquad
   r_s'\geq r_sb(r_s)/\alpha_s,\qquad
   \alpha_s\geq1-s.
   \]
   Below \(r=2/3\) the derivative is positive, which proves the invariant barrier. This does not establish global monotonicity above \(D=4/3\).
4. Fix a horizon \(T\leq1\). If the path crosses the barrier, the lower comparison is immediate. Otherwise put \(\tau=T-s\), write
   \(r_s'=r_sb(r_s)/\alpha_s+u_s\), \(u_s\geq0\), and use
   \[
   F_s=\frac{\alpha_sr_s}{\alpha_s-b(r_s)\tau}.
   \]
   The denominator is positive because \(\alpha_s\geq\tau\) and \(b<1\). The exact derivative is
   \[
   F_s'=
   \frac{\alpha_s[\alpha_s-c(r_s)\tau]}
   {[\alpha_s-b(r_s)\tau]^2}u_s\geq0.
   \]
   The cancellation uses \(b-rb'=c\). Initial and final values prove the sharp lower bound.
5. The lower spectral power-sum inequality yields
   \(D_s'\leq V_s(2D_s-2D_s^2/3)\leq2V_sD_s\).
   Integrating with \(V_s\leq(1-s)^{-1}\) gives the subcritical upper bound, and is not continued through \(s=1\).
6. The unbounded extremizer is checked by its positive density and direct Gaussian integral, not by an unproved general closure assertion. At \(0\leq s\leq1\), with \(a=1-s(1-p)>0\), \(c=a+ps/2\),
   \[
   M_{p,s}(z)=e^{(1-p)z^2/(2a)}(1+pz^2/(2ac)).
   \]
   This verifies its moments, product, integrability, and equality in the comparison.

The main manuscript contains all details, including the abstract class's nonzero-deficit justification. If a tilted law there were Gaussian, the original law would be Gaussian, contradicting its square-exponential integrability beyond the critical value.

## 3. What changes in the crossover statement

The previous own result bounds the quadratic partition ratio \(H_s\). This result bounds the **actual normalized fourth cumulant after tilting**. When \(D_0\to0\) and \((1-s)/\sqrt{D_0}\to\infty\),
\[
D_s(1-s)^2/D_0\to1.
\]
For \(s=1-\lambda\sqrt{D_0}\), fixed \(\lambda\geq0\),
\[
\liminf D_s\geq\frac{12}{(2\sqrt3\lambda+5)^2}.
\]
No unique crossover function, thermal Binder monotonicity, or original \(D_0\) lower bound is inferred.

Independent finite spins give an exact obstruction to removing the perturbation: \(D_{n,0}=2/n\to0\), while the critical tilted deficit satisfies
\(D_{n,1}\geq12/(5-\sqrt{6/n})^2\) for \(n\geq2\). The original variables converge to a Gaussian by the elementary \(\cosh(z/\sqrt n)^n\) limit. The lower floor follows from this new theorem and does not require importing a quartic Curie–Weiss limit.

## 4. Original-model source and limits

For every **real** \(N\geq1\),
\[
b_N(x)=e^{-|x|^2/(2N^2)},\quad
S_N=\sum_xb_N(x)\sigma_x,\quad
X_N=S_N/\sqrt{E_{\mu_{\beta_c}^{\rm f}}S_N^2}
\]
is a bounded positive-source random variable at that fixed \(N\). The prescribed infinite critical free state is retained.

The proof first takes finite free volumes with a fixed finite source. It then increases source support at fixed \(N\), using deterministic uniform tails from \(\ell^1\) summability. Variances stay bounded below and converge to the positive original variance. On a fixed compact interval of \(s\), every tilted moment and differentiated moment is bounded by a constant depending on that fixed source. Locally uniform complex mgfs and Hurwitz preserve Lee–Yang. Applying the finite comparison after these fixed-source limits yields the all-real statement
\[
D_{N,1}\geq12/25.
\]
No moving-volume/scaling interchange is asserted.

The \(s=1\) law includes a nontranslation-invariant summable rank-one ferromagnetic interaction. It is not the law in the original problem. No pure-power exponent, field limit, signed Schwartz convergence, OS/clustering or Möbius covariance is obtained.

The signed-source calibration uses a single edge with \(\tanh J=1/2\), \(S=\sigma_1-\sigma_2\), whose exact law has masses \(1/8,3/4,1/8\) at \(-2,0,2\) and deficit \(-1\). This makes the source-positivity restriction visible; it is not presented as new Lee–Yang theory.

## 5. Exact author-package identities

| File | UTF-8 bytes | LF count | SHA256 | Git blob SHA1 |
|---|---:|---:|---|---|
| work/lee-yang-spectrum.md | 24,599 | 401 | 7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee | 862e7464635531f23ac828e978795f93358b12d3 |
| check/lee_yang_spectrum.py | 12,605 | 348 | 78714550f3f98a89efaaad72745e593ce1fa2778f5b7204b37d2f7a5eb3ad8eb | 6e43b4b1918366210ff04a54754bb44b8324d7a4 |
| check/lee_yang_spectrum.json | 18,635 | 532 | cfb0f24abce3ced3d62354665a145ae6cfee13659598b743326fc7e13344aa25 | 0b454df736f9b2545101ce3a03774aaaa9744a7b |

This handoff's own hash and byte count are in the separate author-freeze record, avoiding self-reference. Parent and reviewer receive all four identities before review.

## 6. Single-run exact check and retained exploration

The **only** exact checker invocation was
\[
\text{uv run --no-project --python "\$CODEX\_PRIMARY\_RUNTIME\_PYTHON" python check/lee\_yang\_spectrum.py}.
\]
It ran under Python **3.12.14**, started at **2026-10-09T10:51:49.287522+00:00**, and finished at **10:51:49.314138+00:00**. Its exit code was zero and its result is **PASS, 225 exact assertions**.

Its scope comprises four symbolic rational-polynomial identities, ten finite Ising source calibrations on a single spin/edge/path/square/cube with **572** spin-configuration visits in total, twenty exact Gaussian-polynomial source/tilt states, and the separate four-configuration signed edge. It does not enumerate an infinite model, test a critical exponent, approximate a zero numerically, or provide evidence for an unproved asymptotic.

The first exploration was a **different, earlier program**, executed once at **2026-10-09T10:35:21.863424+00:00**. Its complete source and original JSON output are embedded as data in both the checker source and the saved result; the checker does not execute it. It used Python's random seed **337009**, 1,500 cases at each \(n=3,4,5,6,7,8\), positive source weights \(10^U\), \(U\) uniform on \([-2,2]\), independent edge inclusion probability \(1/2\), and included couplings \(10^V\), \(V\) uniform on \([-3,1]\). It exhaustively summed the \(2^n\) spin configurations within each selected model using floating-point arithmetic, then tested
\(2m_4^2-m_6-m_4<-10^{-7}\) for its variance-normalized moments. No witness was found.

- Original exploratory program: **1,172 UTF-8 bytes**, SHA256 **93e03b28118cf39e703fadd2e8e6f6f1c738512f94a2ba2b179bb2ffe47bb9d7**.
- Original exploratory output: **475 UTF-8 bytes**, SHA256 **db9733c9702a119b551345ad07877e3556af4a55b9b793155bb7c79e5e353825**.
- The exact output bytes were verified by reconstructing its JSON with the original two-space indentation and final LF. No mathematical program was rerun for that metadata comparison.
- Retained scratch copies: /tmp/ising337-ly009-rankone-explore.py and /tmp/ising337-ly009-rankone-explore.json. The durable content is embedded in the published candidate files and does not depend on those scratch copies.

This floating search supports only the statement that no threshold-crossing derivative was found in those 9,000 selected finite cases. It proves neither global monotonicity nor an exact derivative sign in every sampled case. No unobserved exact critical coupling is attached to it.

One nonmathematical file-materialization attempt was rejected by apply_patch before creating a file: a malformed Add File hunk omitted a leading plus on a displayed-equation line. The reported error was “invalid hunk at line 191”. The patch was regenerated by prefixing every body line programmatically, and succeeded. This was not a mathematical failure or a test rerun. A short paragraph defining the abstract sharpness class and its moment-domain justification was added before the single exact checker run and before author freeze.

## 7. Source identities, actual read scopes and novelty boundary

### 7.1. Own retained sources

| Source | Bytes | SHA256 | Git blob SHA1 | Actual scope this batch |
|---|---:|---|---|---|
| work/zero-spectrum.md | 21,399 | 03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f | ecd02474ac8f227c4202eaf30dd589d060e99367 | Complete proof, including recovered end after the initial broad search output was truncated. |
| msg/zero-spectrum.md | 3,453 | ce2b302e936423bd0700f76a27a886ac489a489ce6ae808fea31bd7d822d586e | 2e9a902ef6ceabe065c9f971510c38016567f6ad | Complete handoff. |
| msg/information-flow.md | 7,071 | afac79dec34e59f45e7ede7256861174cfd58ecaa048c1aaf1c8445f8bd7fc29 | d3c9057dc41fdbb75568293f43604de13a937b3b | Complete file, including the full independent zero-spectrum review and its final domain/provenance addenda. |
| work/cluster-compensation.md | 26,330 | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 | 533f069123e2a9672cab88ee6a677559beac9a84 | Complete relevant Section 4; selected higher-moment section for overlap checks, not a new dependency. |
| work/mixed-response.md | 24,483 | 590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0 | 7723e9a68979a67701f8f6709a8a625aedadab14 | Relevant index/search entries only; no claim of a fresh full proof read or new theorem adoption. |

The main old proof's exact final identity agrees with the last addendum of its preserved nonauthor review. Its Gaussian-polynomial density and elementary heat-flow identity are inherited with attribution. Its sharp \(H_s\) bound is not needed for the new LYS20 comparison proof.

The initial source/README search returned truncated broad output. It was used only to locate files; it was not treated as complete reading. The old main proof and handoff were read directly, and the missing end was explicitly retrieved.

### 7.2. Primary literature

- **Charles M. Newman (1975):** [paper PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), [DOI 10.1007/BF01608542](https://doi.org/10.1007/BF01608542). This batch successfully retrieved the actual ten-page PDF's extracted text. Sections 1–2 through Theorem 7 were read: the weighted Lee–Yang theorem statement, product Proposition 2 with proof, and cumulant/moment/power-sum statements and proofs. PDF screenshot calls for pages 0–2 were also issued; no additional mathematical premise depends on a screenshot-only interpretation. The product and weighted theorem are the classical inputs, and the few exact coefficients needed here are rederived in the manuscript. The later field-theory construction is not imported.
- **Camia–Jiang–Newman (2022):** [arXiv:2111.05146v2 HTML](https://arxiv.org/html/2111.05146v2), [DOI 10.1007/s10955-022-02935-1](https://doi.org/10.1007/s10955-022-02935-1). Read the complete main definitions, Theorem 1 statement and its hypotheses, Remark 3, Section 2.1 including the convolution proof, Section 2.2's product statement, and Lemma 3 plus its proof. Theorem 1's later classification proof was not adopted or freshly reviewed. The earlier own note already records the critical rank-one perturbation and its \(H_s\) bounds. The new work does not attribute those mechanisms to this batch.
- The actual CJN introduction and Remark 3 already identify non-Gaussian critical Curie–Weiss perturbation limits from Gaussian \(d\geq4\) original regimes, and allow taking the block magnetization from the unique infinite-volume state. Root was informed of this overlap for its separate row-norm/coupling-stability note. A text search for “row” had no match, and the read portions contained no explicit maximum-row-norm formulation. This is not a literature-wide priority claim for that separate inference.
- Broad primary searches about Lee–Yang kurtosis/monotonicity and the exact constant found no directly adopted further theorem. Search-result snippets were not mathematical premises. The Binder/Potts article and other returned pages were not used.

### 7.3. Mandatory inputs

The full repository AGENTS.md was read; it was not edited. AGENTS2.md was not read. The unit inputs, read in full, have these identities:

| Input | Bytes | SHA256 |
|---|---:|---|
| ENTRY.md | 5,979 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2,354 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1,567 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |

### 7.4. Discarded directions and roles

The first independent ideas were compact spectral coordinates, a Stieltjes magnetization transform, first-zero bounds and detection by a fixed positive probe. Their overlap with already attributed own/peer work was identified before writing them as new results. No other unit's file was changed, and no new peer proof is used in this theorem.

The sharp comparison was derived by this author. Root directed the initial distinct-route search, required the modified/original model distinction, and authorized continuing the quantitative endpoint-floor candidate after the overlap check. Root did not supply LYS19–LYS20 or the sharp constant's derivation. Root's separate 4D coupling-norm application is not part of this manuscript.

The assigned complete nonauthor reviewer is **radial_spatial009**, who reported no prior participation in these derivations. After author freeze, lee_yang009 is separately assigned to review **iic_capacity009**. That later review will be a different package and will not edit this frozen author packet.

## 8. Remaining use and stopping point

The result settles a concrete loophole in interpreting rank-one deformations: critical artificial tilts universally have a macroscopic fourth deficit, while every fixed subcritical tilt preserves original Gaussianity quantitatively. It does not advance the original non-Gaussian gap by a spatial estimate.

Useful next evidence would be an original-geometry comparison controlling removal of the added interaction, a uniformly bounded original critical tilt normalizer, or a lower deficit at a subcritical strength bounded away from one. Without such evidence, a newly observed \(s=1\) non-Gaussian amplitude should not reopen the same inference.

No git or forum operation was performed by this author. Only the four allocated own-unit files and scratch metadata were written. Concurrent files and all other units remain untouched.

