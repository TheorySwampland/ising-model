# Independent complete review of the radial endpoint expansion

**Unit:** Ising 3.3.7.  
**Batch:** 007.  
**Date:** 2026-10-09 UTC.  
**Reviewer:** radial_matching007.  
**Author reviewed:** radial_endpoint007.  
**Verdict:** **PASS** for the complete frozen manuscript RE1–RE33 and its unnumbered assertions in their stated scopes. No mathematical repair was required. The original non-Gaussian conformal scaling-limit target remains **OPEN**.

## 1. Independence, actual reading, and frozen identities

The reviewer had no role in deriving the endpoint moment expansion, changed-edge primitive, local-kernel estimate, range-two obstruction, or original-state response. The reviewer's separate matching manuscript uses the older GC/PT radial paths and includes a uniform variance-fraction argument proposed by root; that is a separate theorem and did not contribute to RE1–RE33. Common reading of GC/PT is a shared dependency, not coauthorship of this endpoint manuscript.

The complete new manuscript, complete handoff, entire new checker, and entire saved output were read. Their identities were computed independently from their full bytes:

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [Mathematics](../work/radial-endpoint.md) | 28,091 | 1775bb9a0adcc1df2e8309756ff02bc84016bf0fae361734c95df0682d517443 | 727d7cbc22b3635d3433705f96e640991fea43c5 |
| [Author handoff](radial-endpoint.md) | 11,526 | 8703704e4defb2363ad2259d59adf2894a2e6f06309c0df19946b5d8ec7e5cd2 | 3b8e5ea27de85568b7903470aad88f6c2a8e10b8 |
| [New exact checker](../check/radial_endpoint.py) | 8,422 | 6f30540f519ce0628d028aaccfd5d250f5d9d71814b0e65b82419eb7f0cb04a9 | dc5907c985fb4ff8b3548592452426e8ce9901d2 |
| [Saved output](../check/radial_endpoint.json) | 1,518 | e4fb3086e6a5870db2ce77e43b1f811979352e30217afaea4b81d445eb708bbb | 76dd6efea6c10a72e1bda865293968f409867929 |

The source has exactly RE1–RE33 in order. A static artifact audit verified its mathematical delimiters, control characters, newline, local links, the checker's syntax, valid output JSON, its PASS status and embedded script SHA256. No checker was executed during review; the reviewer did not edit any old or new author file.

One minor handoff-only typographical issue was reported to root and the author: its first displayed density omitted the backslash before the sum command in the edge energy. The correctly typeset RE1 definition and all mathematics were unambiguous and unchanged. The author inserted precisely that one backslash. The reviewer independently reversed that single insertion in memory and recovered the complete prior handoff's 11,525 bytes, SHA256 fd9296ae2de5ebb6f1e902206b2884d1a550cfa5be091551019814be407c43de, Git blob 474fdda9f2740b18389f571e3b364ca825b9e991. The table binds the corrected handoff. The proof/code/output hashes were rechecked and remain unchanged. This is a localized author-executed post-review typography repair, not a mathematical correction or collaborative replacement proof.

## 2. Dependency and primary-source boundary

The complete repository guide and own ENTRY.md, input/problem.md, and input/README.md were read before the research and review work. AGENTS2 was not read. The original prescribed state, fixed pure-power normalization, all-real mesh convergence, every real Schwartz mixed moment, non-Gaussianity, full OS/clustering, smooth separated kernels and full Möbius-domain requirement remain the standard.

The actual adopted older mathematics was read, including the following portions:

- [GC](../work/gaussian-cluster.md): the finite Gaussian/sign definitions and surrounding moment argument, full Sections 7–8 (GC23–GC40), and now the complete hard-endpoint coefficient and failure/interface sections through GC44. The exact one-dimensional Laplace expansion used by RE31 was read and its coefficients recomputed.
- [GC review](gaussian-cluster-review.md): its verdict, identities, correction and source/dependency scope, together with the complete radial-path, actual-coupling, uniform-local-endpoint, hard-correction and failure review sections. Its independent reviewer is cubic_amplitude006. The unrelated auxiliary sign-field theorem is not being adopted or freshly reviewed here.
- [PT](../work/pinning-tangent.md) and its [actual full review](pinning-tangent-review.md): both read completely. The review gives the negative bounded-correction Laplace majorant and verifies the exact containing-set-dependent diagonal and its uniform bounds. Its complete PT1–PT12 reviewer is cluster_spatial006.
- [IF](../work/information-flow.md): the opening through the complete IF1–IF3 argument was read. Only the terminal fixed-target critical plus-boundary limit in IF3 is used here; its infinite-plane theorem, Ding–Song–Sun step, and information identities are not new assumptions of RE20.

The identities actually checked are:

| Dependency | Bytes | SHA256 |
|---|---:|---|
| GC proof | 47,436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| GC review | 39,494 | 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683 |
| PT proof | 14,055 | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| PT review | 17,511 | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 |
| IF proof | 12,473 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae |

**Fresh primary check.** The reviewer opened Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3), and read the actual opening, finite/free/plus conventions, hypotheses C1–C4, Theorem 1.2, the reflection-positive/transient-walk application and Corollaries 1.4–1.5. The retrieved version is v3, 29 June 2014; session retrieval turn221view0. Unit nearest-neighbor couplings on \(\mathbb Z^3\) satisfy the stated hypotheses. The adopted conclusion is vanishing critical plus magnetization, hence the fixed finite sum in IF3 tends to zero. The previously approved full random-current proof was not reread without a new risk. No critical rate, shifted-temperature uniqueness, or critical surface for the effective range-two model is imported.

The remainder of this review checks the new derivations directly. No external convexity, mixing, or cluster-expansion theorem substitutes for the stated local arguments.

## 3. Volume-uniform radial moments and the \(t^{-2}\) remainder

### RE1 and RE4–RE6: existence and conditional estimates

The absolute row bound implies that the precision matrix of RE1 has quadratic form at least \((t-D-B)|r|^2\). Thus, for the displayed sufficiently large \(t\), every finite graph has all polynomial moments and differentiable edge partition integrals. Constants in later inequalities are obtained from row sums, not a finite-volume spectral gap of the unpinned model.

For the one-site potential,
\[
 V_h''(r)=q+t/r^2\ge q,\qquad V_h'(r_0)=0,
\]
and \(V_h'(1)=d_x-h\). Integrating the lower derivative slope between \(1\) and \(r_0\) proves RE4 for either sign of the displacement. The mode exists and is positive because \(V_h'\) increases from \(-\infty\) to \(+\infty\).

Integration by parts against \((r-r_0)^{2k-1}\) has zero boundary terms for the relevant \(t>0\); the density is \(O(r^t)\) at zero, and the shifted polynomial remains finite there. The product with \(V_h'\) is integrable since its worst zero-end behavior is \(O(r^{t-1})\). The pointwise monotonicity bound gives RE5 with the Gaussian even-moment recursion. The field \(h\) need not be bounded or positive.

With \(M_p=\max_x\|r_x\|_p\) taken in an already existing finite measure, conditional Minkowski gives
\[
 M_p\le1+C_pq_{\min}^{-1/2}
              +q_{\min}^{-1}(D+BM_p).
\]
At the stated threshold \(B/q_{\min}<1/2\); solving this finite inequality is uniform in the number of sites. The same mode argument around one gives \(\|r_x-1\|_p=O(t^{-1/2})\). Increasing \(p\) to an even integer gives every asserted fixed \(p\).

The variance bound RE6 uses \(EV_h'=0\), \(E(RV_h')=1\), and the two-copy covariance identity. Since \(V_h''\ge q\), it yields \(\operatorname{Var}_hR\le1/q\), and differentiation of the normalized one-site mean gives the same bound on its field derivative. No square integrability of \(1/R\) is required.

### RE7–RE9: no circular use of the improved moments

The test \(r\) gives \(qER^2-hER-t=1\). Expanding \(R=1+\delta\) proves the conditional identity RE7 with its stated signs and constant \(1-d_x+h_x\).

The conditional field is measurable in the conditioning, so conditional Jensen permits
\[
 \|h_x\bar\delta_x\|_2\le\|h_x\delta_x\|_2,\qquad
 \|\overline{\delta_x^2}\|_2\le\|\delta_x\|_4^2.
\]
The already established rough fourth moments therefore prove RE8, \(\|\bar\delta_x\|_2=O(t^{-1})\), before any sharper distinct-site estimate is invoked.

All three identities RE9 were independently re-expanded. For a common calculation,
\[
 r\,V_h'(r)
 =d_x-h_x+(2q_x-h_x)\delta_x+q_x\delta_x^2.
\]
Multiplying successively by \(1,\delta_x,\delta_x^2\) and matching the derivatives of \(r,r\delta_x,r\delta_x^2\) gives the three displayed lines, including \(1+2m_x\) and \(2m_x+3v_x\).

The inference order is valid:

1. The rough \(L^p\) bounds and RE8 give \(E(h_x\delta_x)=O(t^{-1})\) using only the rough Cauchy–Schwarz estimate for distinct-site products.
2. They also give \(E|h_x\delta_x^2|=O(t^{-1})\), \(E|h_x\delta_x^3|=O(t^{-3/2})\), and \(E\delta_x^4=O(t^{-2})\).
3. The last RE9 identity then yields the **signed** third moment \(w_x=O(t^{-2})\).
4. The middle identity gives \(v_x=(2t)^{-1}+O(t^{-2})\).
5. Substitution into the first, with \(Eh_x=s_x+O(t^{-1})\), yields
   \[
   m_x=(1-2d_x+2s_x)/(4t)+O(t^{-2}).
   \]

This uses cancellation in the signed third moment; a rough absolute third-moment estimate would be weaker. Every coefficient remains controlled only by the fixed row/diagonal bounds.

### RE10, RE2–RE3: distinct-site cancellation

The deterministic field \(s_x\) is uniformly bounded. At that field the rough second moment and RE7 show \(a_x(s_x)=O(t^{-1})\); \(2q_x-s_x\) stays bounded below by a positive multiple of \(t\). The mean's \(1/q_x\) Lipschitz bound then gives
\[
 \|a_x(h_x)-a_x(s_x)\|_2
 \le q_x^{-1}\sum_y|K_{xy}|\|\delta_y\|_2
 =O(t^{-3/2}).
\]
For \(y\ne x\), \(\delta_y\) is measurable in the conditioning, so multiplying this difference by its \(O(t^{-1/2})\) norm and adding \(a_x(s_x)m_y\) gives \(E\delta_x\delta_y=O(t^{-2})\). Combining the two means proves RE3 with the exact coefficient
\((1-d_x-d_y+s_x+s_y)/2\).

There is no assumed independence of radii, typical-sign restriction, or unbounded-volume expansion in this argument. RE1–RE10 pass.

## 4. Changed-edge primitive and all conditional sign kernels

The derivative of RE11 with respect to one unordered edge is
\[
 \frac14[(2s_x+1-2d_x)+(2s_y+1-2d_y)]
 =\frac{1-d_x-d_y+s_x+s_y}{2}.
\]
Differentiating the radial partition function in that same unordered edge gives \(Er_xr_y\), with no factor of two. A straight interpolation of two signed edge arrays preserves the absolute row bound by convexity. The diagonal is held fixed, even when its selected value depends on \(t\) or on the original containing box. Integrating the uniform RE3 remainder therefore proves RE12 with only \(\sum_e|\Delta K_e|\) as its cost.

For full sign patterns, orthant integration produces exactly the radial partition functions at \(K^\sigma_{xy}=J_{xy}\sigma_x\sigma_y\). A change supported on \(S\) changes absolute edge weight by at most \(2B|S|\). RE16 follows, including sign configurations that are very unlikely under the measure.

For a conditional law on any subset \(\Lambda\), any two interior patterns differ only in \(\Lambda\). Hence the oscillation of the logarithm of the conditional density ratio is bounded by \(C|\Lambda|t^{-2}\). If that logarithm is \(F\), interpolation \(q_s\propto qe^{sF}\) has derivative \(\operatorname{Cov}_{q_s}(\mathbf1_C,F)\). The bound by \(\operatorname{osc}(F)/4\) follows directly by conditioning on the event \(C\) and using \(p(C)(1-p(C))\le1/4\). This proves the linear TV estimate RE17 without an exponential-in-volume conversion or a mixing assumption.

Expanding \(E_x^2\) gives twice each unordered pair of distinct neighbors, whereas summing the linear stars counts each original edge twice. These multiplicities give precisely RE18. If a graph has triangles, the extra pair coefficients may coincide with original pairs and must be added, as stated. Every coefficient is nonnegative for sufficiently large \(t\). That is a finite ferromagnetic-law statement, not criticality. RE11–RE18 pass.

## 5. Original critical boundary passage and source costs

For RE19, the continuous family is exactly GC23/GC31; the retained diagonal is \(6\beta_c\), even at the free Ising boundary. Changing only signs in \(\Lambda_R\) and bounding the primitive's derivative instead of retaining it gives an oscillation \(C|\Lambda_R|/t\) against the exact original Ising conditional kernel. Since \(H\supset\Lambda_{R+1}\), every original edge touching \(\Lambda_R\) is available.

Averaging this comparison over the softened law's exterior signs gives a mixture of exact original kernels. Finite DLR similarly gives such a mixture for the restriction of the prescribed critical free state. Monotone coupling brackets both by the finite plus/minus kernels. The disagreement union bound on \(K\) is
\[
 \sum_{x\in K}\tfrac12
   \big(\langle\sigma_x\rangle^+_{\Lambda_R}
       -\langle\sigma_x\rangle^-_{\Lambda_R}\big)
 =\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.
\]
This verifies the TV convention and factor in RE20. Only when \(R\to\infty\), for fixed \(K\), is critical plus-magnetization continuity used.

For PT, \(d_{H,x}(t)=6\beta_c+(G_H(x,x)^{-1}-1)t/(1+t)\) stays uniformly bounded by the previously proved diagonal Green bounds. The signed-edge interpolation does **not** recompute \(G_H\) after changing a sign. Thus the same local argument applies to each fixed \(t,H\), without any consistency claim for intermediate-volume softened measures. Both GC and PT exist for the omitted bounded interval \(1\le t<T\), so TV \(\le1\) extends the estimate there after increasing the constant.

The arbitrary joint limit of exhausting \(H\) and diverging \(t\) is justified by fixing \(K,R\), paying the local term, and only then increasing \(R\). A growing \(K\) carries the displayed boundary sum. For an observable bounded by \((\sum|b_x|)^m\), the supremum-event TV convention gives the additional factor \(2(\sum|b_x|)^m\), exactly RE22. No growing-source moment or critical-scaling interchange is inferred. RE19–RE22 pass.

## 6. Distance-two sharpness and the exact operator decomposition

An original cubic-lattice edge receives the coefficient written in RE23. A pair at displacement \(2e_i\) has one common neighbor; a face diagonal has two when both intermediate vertices are present. Each common neighbor contributes \(\beta_c^2/(2t)\) to the effective pair energy.

For the log-odds at \(x\), a pair coefficient \(J^{\rm eff}_{xz}\) appears as \(2J^{\rm eff}_{xz}\eta_z\). Changing \(\eta_z\) from minus to plus changes log-odds by \(4J^{\rm eff}_{xz}\). This gives the factor \(2\beta_c^2c_H(x,z)/t\) in RE25. The two \(O(t^{-2})\) one-site log-odds errors remain uniformly \(O(t^{-2})\).

Bounded diagonal tuning alters only original-edge terms at first order. An \(O(t^{-1})\) change of either nearest-neighbor factor in the generated pair coefficient changes that coefficient only at order \(t^{-2}\). Thus the contrast survives the entire class RE24. Every fixed nearest-neighbor specification, even with arbitrary couplings and a site field, gives the same conditional probability on the two environments. The triangle inequality gives the lower bound RE26 for log-odds. The actual log-odds stay bounded by the row bounds, so the logistic derivative is bounded below between them; the corresponding positive \(c/t\) lower bound for at least one conditional TV error follows. It is not a lower bound for unconditioned cylinder marginals.

The operator identities were also recomputed directly. Since
\[
 A_H=6I-L_H,\qquad
 \sum_xE_x^2=\beta_c^2\sigma^TA_H^2\sigma,\qquad
 \sum_xE_x=\beta_c\sigma^TA_H\sigma,
\]
substitution gives
\[
 A_d=-9\beta_c^2|H|+\frac{\beta_c}{4}\sigma^TA_H\sigma
                       +\frac{\beta_c^2}{4}\|L_H\sigma\|_2^2.
\]
The middle term is \(\mathcal E_{\beta_c,H}/2\), proving RE27 including boundary vertices. The corresponding pointwise identity at \(x\), multiplied by \(\lambda_x\) and summed, counts a nearest-neighbor edge with coefficient \(\lambda_x+\lambda_y\), proving RE28 for finitely supported signed weights.

No continuum irrelevance argument follows from this exact microscopic algebra. The independent conditional contrast prevents discarding the whole range-two term by temperature retuning. RE23–RE28 pass.

## 7. Finite-support response in the prescribed original state

RE29 keeps every radius outside the fixed finite set \(S\) equal to one. Its edge sum includes exactly the original edges touching \(S\), including crossing edges, each once. The exterior spins enter through a finite cylinder. For sufficiently small positive \(\varepsilon\), the growing positive radial quadratic terms dominate the finite interactions and boundary fields, so each numerator integral is finite. There are finitely many relevant sign patterns; hence \(W\) is a positive bounded cylinder function. RE30 is therefore an actual normalized perturbation of \(\mu_{\beta_c}^{\rm f}\).

At radius one the numerator's interaction factor is \(e^{\mathcal E_S(\sigma)}\). The displayed prefactor cancels it, and the denominator cancels the remaining diagonal and leading radial normalization. Thus the zero-softening limit is precisely \(W_0=1\); no sign-dependent normalizer has been omitted.

The inherited one-variable Laplace correction is
\[
 g''(1)/4+g'(1)/4-g(1)/12.
\]
With \(T_x=(\varepsilon\lambda_x)^{-1}\), its first-order coefficient is multiplied by \(\lambda_x\). For the numerator,
\[
 g_x'/g=E_x-6\beta_c,\qquad
 g_{xx}''/g=(E_x-6\beta_c)^2-6\beta_c.
\]
Subtracting the denominator's coefficient, obtained by setting \(E_x=0\), leaves exactly
\[
 \frac{\lambda_x}{4}
   [E_x^2+(1-12\beta_c)E_x].
\]
At first order, mixed-coordinate Taylor terms and products of cubic terms from distinct coordinates have zero integral under the product centered Gaussian. The same-coordinate cubic square is already included in the displayed one-variable constant correction. The same fixed-dimensional domination as in the actually read GC41 proof controls the remainder; fixed positive \(\lambda_x\) only changes Gaussian constants. This verifies RE31 uniformly over the finitely many cylinder patterns. It is not a statement uniform as \(S\) grows.

Because that remainder is bounded as a cylinder function, multiplying by any \(\mu\)-integrable \(F\), integrating, and differentiating the normalization is justified by domination. It gives RE32, \(\operatorname{Cov}_\mu(F,A_\lambda)\), as a right derivative. Negative softening is not presumed to define a measure.

Every fixed absolutely summable spin source and all its powers are bounded, so they are within this scope even for signed sources. Differentiating \(3-M_4/V^2\) yields exactly
\[
 -\operatorname{Cov}(X^4,A_\lambda)/V^2
 +2M_4\operatorname{Cov}(X^2,A_\lambda)/V^3.
\]
The variance-normalization term is present, and \(V>0\) is explicitly assumed. All expectations are those of the original state. No sign for this combined response, or relation to the positive Gaussian-start derivative, is asserted. RE29–RE33 pass.

## 8. Complete static checker and saved-output review

The checker was read in full, without execution. Its finite polynomial ring uses coordinates \(t,d,h,\delta\). Differentiating \(r\delta^k\), \(k=0,1,2\), and multiplying its score after clearing the single \(1/r\) factor checks exactly the six polynomial identities underlying RE9.

The graph loops are an isolated vertex, a three-site path, a square, a six-leaf star and a \(2\times2\times2\) cube. Their spin-pattern counts are \(2,8,16,128,256\), totaling 410. There are three rational coupling choices and two lattice-Laplacian weight choices. The saved counts can be checked directly from the loop structure:

- Primitive derivatives:
  \[
  3(8\cdot2+16\cdot4+128\cdot6+256\cdot12)=11760.
  \]
- Weighted operator identities: \(410\cdot3\cdot2=2460\).
- Distance-two vertex pairs: \(1+2+15+12=30\).
- Conditional/retuning contrasts:
  \[
  3(1\cdot2+2\cdot4+15\cdot32+12\cdot64)=3774.
  \]

The centered difference in one edge is exact for the quadratic primitive; it is not a numerical derivative approximation. The retained diagonal six is used even on boundary and isolated vertices. The mixed two-spin contrast cancels all heterogeneous diagonal-derived nearest-neighbor terms and the independently added signed nearest-neighbor retuning, leaving the asserted common-neighbor coefficient.

The saved JSON agrees with those counts, has status PASS, and embeds the exact independently computed checker SHA256. Couplings \(1/5,2/9,3/7\) are explicitly illustrative rational values, not approximations to \(\beta_c\). The tests are coefficient checks; the general uniform radial theorem and original-state limiting passage are supported by the analytic proofs reviewed above. No remaining concrete risk warranted a rerun.

## 9. Final disposition

All RE1–RE33 and the unnumbered scope statements pass complete nonauthor review. The manuscript proves a local log-odds expansion with uniform \(t^{-2}\) error, the corresponding conditional TV estimate, an improved \(t^{-1}\) return to the original critical state with its boundary sum, a locally sharp distance-two obstruction to nearest-neighbor tuning, exact microscopic operator identities, and a genuine finite-support response of the prescribed state.

The proof does not establish a whole-volume expansion without volume cost, effective-model criticality, irrelevance of the lattice-Laplacian square, a sign for the normalized original-state response, a critical-scale non-Gaussian amplitude, a spin exponent or fixed normalization, the full real-mesh law/moment limit, OS/clustering for that limit, separated smoothness, or Möbius covariance. Its proposed continuations retain those missing estimates.

No mathematical correction or collaborative proof repair arose in this review. The reviewer wrote only this new review file and did not edit author files, other units, Git references or the forum. The author's one-character handoff typography repair is fully recorded in Section 1.
