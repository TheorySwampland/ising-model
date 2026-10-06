# Source-branch final review of the complete Taylor ghost-annulus theorem

Research date: 2026-10-06 UTC. Reviewer: source_batch14, unit 3.3.2. This is a review of the radial author's complete probabilistic theorem. It is separate from the source branch's own finite field-removal derivation. Developmental collaboration is disclosed below.

## 1. Frozen object, read scope and verdict

**Pass.** The final author file “batch14-radial-full-taylor-ghost-annulus.md” has 31,643 bytes, SHA-256 “7b0e40ce9561df4168075d549b761946c7ead4f3262156ac1582c37eadf72217”, and Git blob “d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b”.

All 513 lines, GA1--GA41 and every proof and limitation section, were read at the preceding 31,618-byte version with SHA-256 “5cc268df661ad4830ef91057eb97933f8fc4ec5981f676c4f82928e98690656d”. The only subsequent change replaces the source-description sentence after GA35 by: “The exact exterior-source numerator and the original full-source normalizer remain part of that theorem.” Reversing this one replacement reproduces the completely read bytes exactly. The final wording, its location and both hashes were checked. No mathematical change is hidden in this final delta.

The complete exact peer pair-IIC author note, 646 lines and equations (1)--(51), was also read and independently reconstructed. Its 28,986 bytes have SHA-256 “ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c” and Git blob “506c1e26fec2d199b99808cc499b86ac24cca65e”, at checkpoint ebfb540c78310f8b4ed4da2ea20fb96508fa8633. Its fixed-family mixture estimate (40), rather than its final window exponent, is the input used in GA30. The separate peer review was fully audited by the radial branch; this source-branch supplement does not claim an additional complete read of that peer review.

The reviewed conclusion is the actual full odd Taylor first-current local TV bound
\[
\sup_{\substack{\|x\|_\infty\le AN,\ 0<z\le Z\\
1\le n\le\lfloor N^\delta\rfloor}}
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^{z}|_{E(x+\Lambda_n)},
\mu_{x\infty}|_{E(x+\Lambda_n)}
\right)
\le C_{A,Z,\delta}(\log N)^{-1/2},
\qquad 0<\delta<1/3.
\]
It retains complete integer counts and permits a fixed positive tilt. The repaired and far-conditioned local laws additionally converge in both chi-square and relative-entropy orientations on logarithmic windows with exponent below \(1/70\). These statements are correctly distinguished from the still unresolved radial signed-response and full-field obligations.

## 2. Exact source and field-removal checks

The source projection is exact. Under the augmented pair law with sources \(x,g\), the total ghost count is odd; deleting the ghost edges leaves ordinary sources \(\{x\}\triangle P(\mathbf p)\). All ordered lists with a given multiplicity array sum to the original ghost-edge factorial weight. The raw partitions are \(Z_0^h=MZ_0\), \(Z_{xg}^h=H_xZ_0\), and \(Z_{xv}^h=C_{xv}Z_0\). Thus the complete odd denominator remains \(H_x\). There is no truncation in source order, parity-only replacement of multiplicities, or conditioning on a far-list event in GA1.

The local field-removal map in GA10--GA14 is valid. Its canonical strand subset depends only on the labelled total, has empty boundary, avoids the observed ordinary edges, and contains every ghost strand. Flipping it preserves both local integer count arrays and both individual source sets while interchanging the two zero-ghost constraints. The raw ratio is \(G(x,v)M/C_{xv}\le1\). The target ghost-vacuum component supplies a feasible subset when it avoids the window. Projection removes the changed temporary auxiliary; tensoring a common independent ordinary vacuum then gives the stated observed two-color consequence.

The source branch reconstructed this entire finite argument independently in the separate field-removal manuscript. Its coefficientwise two-index pairing has exactly \(m(m-1)/m!\), including coincident positions, and proves \(C_{xv}-G(x,v)M\le z^2\ell_x\ell_v M\).

The only marked-profile bound needed in the annular theorem, GA5, also has a direct check using that same pairing, independently of the stronger normalized-response estimate PR14. For \(g_s=(1-s)f_N+sT_df_N\), write \(\ell_s=Gg_s\), \(H_s=\langle\sigma_u\sinh(zg_s\cdot\sigma)\rangle\), and \(M_s=\langle\cosh(zg_s\cdot\sigma)\rangle\). Its variance is at most one, \(H_s\ge z\ell_s(u)\), and differentiation followed by the two-index bound gives
\[
|\partial_s\log H_s|
\le M_s\left[
\frac{(G|T_df_N-f_N|)(u)}{\ell_s(u)}
+z^2\sum_y|T_df_N(y)-f_N(y)|\,\ell_s(y)
\right].
\]
The complete Gaussian translation estimates PR11--PR13 bound the bracket by \(C_{A,Z}|d|/N\), with \(\ell_s(u)\ge c_A b_N\chi_N\) throughout the interpolation and \(M_s\le e^{Z^2/2}\). Translation identifies its two endpoints with \(H_{N,u}\) and \(H_{N,u+d}\); integrating proves GA5. Thus this review needs no additional positive-field covariance theorem beyond the fully reconstructed pairing and the read Gaussian convolution proof.

The author's convenient ghost-vacuum bound GA15 also checks directly: enlarging a single augmented vacuum by an independent augmented vacuum gives hitting probability \((G^h_{gy})^2=m_y^2\). This is a valid alternative to the source derivation's complete-occurrence bound with coefficient \(1/2\). Both lead to the same order in GA16. The ordinary-boundary/direct-ghost-entry split retains both possibilities, and the exact vacuum decrement is \(E n_{gy}=zf_yH_y/M\).

For the exterior pair law with sources \(v,g\), the denominator changes. Its exact decrement is \(E n_{gy}=zf_yM G^h_{vy}/H_v\), as written in GA21. The macroscopic lower profile for \(\ell_v\) is used before canceling \(b_N\). The resulting \(n^3/(r\chi_N)+n^3/N^3\) terms are indeed absorbed by \(n^2/r+n^2\varrho_N\) when \(n\le N\le C\chi_N\).

## 3. Annular common measure and finite second moments

The local annular switch changes the individual source pair from \((xg,\varnothing)\) to \((xv,vg)\) with exact coefficient \(a_v^h=G^h_{xv}H_v/H_x\). Removing its selected subcurrent leaves sources \(x,v\); hence its feasible event is a subset of the one-hit event. This is precisely what makes the sum of feasible submeasures dominated by \(U\mathbb P_h\).

Both the weighted original law and the annular target mixture have mass one. Their common submeasure therefore loses exactly the averaged target rejection mass. The covariance estimate for a test in \([0,1]\) gives the factor \(\tfrac12\sqrt{\operatorname{Var}U}\). No independence is claimed after restricting to feasibility.

The two-hit inequality GA23 was independently reconstructed from the closed total component of the second marker. Its exterior correlation ratios \(r_{av},r_{vb}\) lie in \([0,1]\), with zero when an endpoint is removed. The inequality \(r_{av}r_{vb}\ge r_{av}+r_{vb}-1\) supplies the required pair-source gain bound. Complementing and applying one-hit switching gives exactly the two ordered paths in GA23. Repeated markers are covered by the stated factor-two upper bound; no higher-hit theorem is used.

All marker moments in a finite calculation belong to the same finite law and use that law's own \(a_v\) and annular normalizers. The final GA27 is an iterated limsup of finite variances. This formulation avoids any need for convergence of a global connectivity event or a claim that an unrestricted infinite-law \(U\) has mean one.

## 4. Ordinary annular denominators and the improved window range

The selected annuli are regular for the ordinary critical covariance. P1 and P3 imply \(g_R\asymp\chi_R/R^3\) and control the same-annulus sum by \(CR^3g_R\). P4 gives geometric decay across the retained separated indices; P2 controls the first cross-annulus quotient. These statements do not assign regularity to the ghost graph.

The decisive normalization is
\[
\frac{\varrho_N}{g_R}
=\frac{\chi_N/N^3}{g_R}
\le C\frac{\chi_N}{N^3}\frac{R^3}{\chi_R}
\le C R/N.
\]
The last inequality is the single native all-ratio sliding estimate in its correct direction. Thus every additive field error on a relevant annular leg is relatively \(O(M/N)\), rather than the weaker estimate from a generic \(R^{-2}\) lower envelope.

The exact cross-annulus two-hit terms after division are
\[
\frac{H_x}{H_v}\frac{G^h_{vw}}{G^h_{xw}},
\qquad
\frac{H_x}{H_w}\frac{G^h_{wv}}{G^h_{xv}}.
\]
Their respective bounds \(1+C(R_k/R_\ell+M/N)\) and \(C(g_\ell/g_k+M/N)\) check. The same-annulus estimate includes diagonal marker pairs. Summing the geometric series in selected-scale indices yields the asserted \(C(L^{-1}+M/N)\) variance bound.

The local mixture in GA29 is the same fixed ordinary mixture as peer (35). Sending the auxiliary remote ordinary endpoint to infinity after holding this family fixed yields peer (40) and GA30. This step requires the family's four regularity properties and separation, not the peer's later abundance parameter restriction. It therefore composes with the independently proved actual-critical abundance theorem for every \(\gamma>3/2\).

The source branch separately reviewed all RA1--RA16. That theorem has an explicit large-upper-radius threshold, a uniform moving-start count, a full short-path/long-separation proof of P2, and an all-exterior proof of P4. The choices \(2\delta<\alpha\), \(\gamma\alpha<\beta<1\) are feasible for every \(\delta<1/3\). The resulting errors \(L^{-1/2}\), \(N^{-(1-\beta)/2}\), and \(N^{2\delta-\alpha}\) prove GA1 with the stated strict range and no endpoint assertion.

## 5. Approximation order, divergences and signed-response boundary

The final author file first exhausts ordinary finite volume at a fixed finite source cutoff, then removes that cutoff with the original Gaussian normalizer. Only after both coefficient limits does it apply the full Gaussian profile and native annular inequalities. An arbitrary fixed cutoff is not claimed to have the complete Gaussian translation profile.

The local count kernel conditional on the finite parity vector is the product of ordinary even/odd Poisson weights. It is independent of sources, volume and added edges outside the observed edge set, and has disjoint parity supports. Thus local full-count TV equals parity TV; the complete integer-count passage in GA32 is justified. The full Taylor list laws pass by convergence of their exact positive normalizers and of countable probability masses with limiting total mass one.

GA34--GA38 keep the far law as a subprobability with denominator \(H_x\), then explicitly define repair or conditioning. If \(l\le L\le K\) is a probability density, the forward bound is \(K\,\mathrm{TV}\). Applying the same bound to \(1/L\) under the other measure gives the reverse bound \(l^{-1}\mathrm{TV}\). Each orientation costs one factor \(R^{35}\), not two. Choosing \(R=(\log N)^\zeta\), \(\zeta<1/70\), makes all four chi-square terms tend to zero, with the explicitly controlled near mass.

The actual unconditioned law is still singular with respect to the local IIC law at every finite \(N\): the positive list \(m=1,p_1=x\) leaves no ordinary source at the root. This does not contradict local TV convergence. The author correctly restricts its density and divergence conclusions to the repaired and far-conditioned laws.

The centered-score identity retains \(F-p\), the exact IIC-centered score and the near subprobability. Its new density fluctuation control does not by itself bound the product after multiplication by the inverse mesh squared. The scalar \(O(1/N)\) Gaussian profile estimate already exists; GA41 is not advertised as a stronger scalar rate. Nor does a local marginal theorem compare the complete selected surplus record that enters the radial primitive.

## 6. Provenance and review status

The exact final author delta, the earlier and later field-removal clarification, complete file hashes and reading scopes are in “batch14-source-final-review-deltas.json” and “batch14-source-ghost-review-input.json”. The own complete Taylor density theorem, source-cutoff construction, native profile proofs and independent critical-annulus review retain their separate source records.

The reviewer collaborated on the developmental field-removal and density arguments and wrote the separate finite lemma. This supplement is an independent reconstruction of the complete radial author's final proof, not an external certification or a claim of independent discovery. The late pair author proof was fully read without editing any peer unit. Its supporting adaptive-gradient proof was read through the required additive and relative estimates; unrelated bridge conclusions are not needed for fixed-family (40).

No current enumeration, numerical simulation or executable mathematical checker was run. Hash scripts verify source identity and exact review deltas only. No mathematical defect remains in the reviewed final file. Pure-power normalization, full-sequence spin-field convergence, a persistent non-Gaussian witness and conformal covariance remain open.
