# Fourth-clock input for the thermal source tensor: premise-adoption audit

Unit: Ising 3.3.3. Auditor: review_native_initial_cost. Fixed repository snapshot: TheorySwampland/ising-model, cfadd1ee6f580f22b2f22d2111ae5d0b2a19f99d. This is a cross-unit use-and-scope audit of existing theorems, not a new clock theorem, a new priority claim, or an additional complete independent-review vote on any ancestor. All peer and author objects remain unchanged.

**Decision.** The self-contained finite fourth-clock comparison in the defect unit supplies exactly M4 in Ising 3.3.6's thermal source decomposition. The old 3.3.1 registry repair already states the corresponding arbitrary nonnegative pair-coupling consequence. Combining that existing input with the separately reviewed sixth-sign input S6 and the thermal manuscript's tensor algebra gives its full initial bound \(\|L\|_{\rm HS}^2\le2304A\). Combining further with the actual-posterior identity CH14 gives \(V_m''''(0)\le2496A\). These are finite-experiment and fixed-source critical conclusions; they do not pay the positive-time posterior hierarchy or its uniform remainder.

## 1. Actual reading, roles, and attribution

This audit freshly fetched and fully read thirteen proof/review texts, totaling 170,366 UTF-8 bytes and 2,318 LF characters, at the fixed snapshot. It independently reconstructed the finite clock argument and its application to the exact thermal direction. The adjacent metadata gives exact paths, blob identities, SHA-256 hashes, byte/LF counts, and individual uses. Two old registry JSON objects were fetched and identity-verified only; their entire contents were not semantically reviewed.

The fully read inputs are: defect signed-energy-product (303 LF), its signed-energy review (163), its normalized clock review (91), and CJN source qualification (56); old 3.3.1 fourth-clock-registry-scope-revised (225) and its complete review (177); 3.3.6 thermal decomposition (341), its actual manuscript review including TD20 and final composition (187), and its distinct external-input audit (105); sixth-sign intake (197) and independent review (84); connected observation hierarchy (281) and complete review (108).

The file named source-cumulant-thermal-decomposition-review.md is the external-input audit, not the complete mathematical review of TD. The latter is thermal-decomposition-manuscript-review.md. Both were read. Similarly the sixth-sign intake's historical filename mentions Shlosman, but the adopted sufficient primary theorem is Sylvester's non-strict sixth-order result, as its actual proof and review explicitly explain.

The finite clock proof and its historical peer reviews retain their credit. FC1 in the old registry repair is an earlier explicit monotonicity use, not a new theorem supplied here. TD's decomposition, chain counting, and constants belong to its authors and reviews; CH's actual posterior recursion belongs to its authors and review; the S6 reconstruction and primary-proof verification belong to that separate intake/review. This auditor's prior Ising 3.3.3 authorship and review work is not counted as an additional ancestor vote. Root requested this source connection and separately read the inputs; that does not create a new independent review of the ancestors.

No external primary paper was reopened in this task. In particular this audit does not claim a fresh full reading of Ginibre, CJN, Sylvester, or Shlosman. The clock input is self-contained in the repository. The sixth-sign repository reconstruction and complete review were fully read and their finite assumptions matched; the historical primary acquisition assertions remain those of their recorded readers. The original global problem remains open.

## 2. The finite clock proof really is a normalized fourth-order comparison

Fix a finite vertex set and a finite pair graph, with free spins and no external field. Arbitrary missing pairs may be adjoined with zero coupling. For real couplings \(\kappa\) and \(J_e\ge|\kappa_e|\), the defect theorem proves
\[
 |U_{4,\kappa}(i,j,k,l)|\le -U_{4,J}(i,j,k,l)
\]
for all four formal positions, including every physical repetition. Here \(U_4=\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle-\sum_{\rm three\ pairings}G_{ab}G_{cd}\), with normalized single-spin expectations.

The proof does not assume the disputed general-order CJN monotonicity. Its finite-group positivity can be checked directly. Uniform matched-parity pairs \(a,b\in(\mathbb Z/8)^V\) have \(32^{|V|}\) states. The map \(\theta=\pi(a+b)/4,\ \phi=\pi(a-b)/4\) has exactly two preimages per vertex onto the pair of four-state angle configurations, giving independent uniform \(\theta,\phi\). The two-element kernel is \((0,0),(4,4)\).

For integer-charge cosine characters, multiply any list of sums and differences. If there are \(m\) factors and \(r\) differences, the uniform integral is
\[
 {2^m(-1)^r\over32^{|V|}}
 \sum_{p\in\{0,1\}^{V}}\left(\sum_{a\equiv p\ (2)}F(a)\right)^2.
\]
Here \(F\) is the corresponding product of cosines for sum factors and sines for difference factors. For even \(r\) this is nonnegative. For odd \(r\), inversion of \(a\) preserves each parity class and negates \(F\), so each inner sum is zero. Arbitrary repeated factors and integer charges are included.

Write \(g_e(\theta)=\cos(\theta_x-\theta_y)\). The two-clock exponent with parameters \(J,\kappa\) is
\[
 \sum_e(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
 +\sum_e(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]
All coefficients are nonnegative. Multiplication by either target-character sum or difference followed by the absolutely convergent exponential expansion gives a nonnegative numerator. Dividing by the actual mixed normalizer \(\mathcal Z_J\mathcal Z_\kappa>0\) gives
\[
 |\langle f_q\rangle^{\rm clk}_\kappa|
 \le \langle f_q\rangle^{\rm clk}_J .
\]
The comparison is normalized throughout; no signed normalizer is replaced by a ferromagnetic one.

The exact replica map
\[
 z_x=e^{i\theta_x}=e^{-i\pi/4}(\sigma_x+i\tau_x)/\sqrt2
\]
satisfies \(2\cos(\theta_x-\theta_y)=\sigma_x\sigma_y+\tau_x\tau_y\). Thus two independent normalized Ising replicas give exactly the clock law. Write \(F_\pm=\langle\cos(\alpha\pm\beta)\rangle^{\rm clk}\). With \(\alpha=\theta_i+\theta_j,\ \beta=\theta_k+\theta_l\), direct multiplication gives
\[
 F_- -F_+=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_l),\qquad
 F_- +F_+=G_{ik}G_{jl}+G_{il}G_{jk}.
\]
Consequently \(F_+=-U_4/2\). Applying the normalized character comparison proves defect equation (16). Repeated physical sites just add integer charges in the same calculation; no distinct-point source theorem or limiting clone construction is needed. Four identical sites give \(U_4=-2\), consistent with both the comparison and its zero derivative.

Taking \(\kappa=J\) also gives \(U_{4,J}\le0\). Hence, if \(0\le J\le J'\),
\[
 U_{4,J'}\le U_{4,J}\le0.
\]
This is the precise fourth-order input already recorded in FC1 of fourth-clock-registry-scope-revised.md. Its review's one historical correction concerned the range of an unrelated FC8 probability parameter, not this finite statement.

## 3. Exact identification with M4, including zero edges and fixed normalization

Use exactly TD's finite experiment: nonnegative pair couplings \(J_{xy}\), nonzero \(w_x\ge0\), \(X=\sum_xw_x\sigma_x\), and baseline \(C=\langle X^2\rangle>0\). The normalized tilt is
\[
 d\mu_\lambda={e^{\lambda X^2}\over\langle e^{\lambda X^2}\rangle}\,d\mu_J.
\]
Since \(\sigma_x^2=1\),
\[
 \lambda X^2=\lambda\sum_xw_x^2+
             2\lambda\sum_{x<y}w_xw_y\sigma_x\sigma_y.
\]
The first term is constant and cancels exactly from numerator and denominator. The second is the pair-coupling path
\[
 J^\lambda_{xy}=J_{xy}+2\lambda w_xw_y,\qquad \lambda\ge0 .
\]
It keeps zero external field and has nonnegative increments on every pair. It does not introduce multi-spin interactions or an overlap/pinned Gibbs model. Its long-range pairs are permitted because the clock theorem is for arbitrary finite pair graphs, not only nearest-neighbor edges.

Apply the preceding comparison to \(J^\lambda\ge J\):
\[
 U_{4,\lambda}(i,j,k,l)\le U_{4,0}(i,j,k,l).
\]
Finite normalized partition functions are real analytic in every real coupling. Therefore the right derivative at zero exists and equals the ordinary derivative, including when some baseline edges are zero:
\[
 \boxed{\ D_XU_4(i,j,k,l)
 =2\sum_{x<y}w_xw_y\,\partial_{J_{xy}}U_4(i,j,k,l)\le0.\ }
\]
This is M4 with exactly TD5's convention. No source coefficient or \(C\) is differentiated. It is valid for every formal observation tuple and every nonnegative finite source, including sources supported at a single site (when the path is constant). It also holds at any fixed nonnegative point on this finite pair-coupling path; this last observation is not a statement about a noisy posterior.

For completeness, differentiating the three pair products in the definition of \(U_4\) gives six positional terms:
\[
 D_XU_4(J)=\operatorname{Cov}(X^2,\sigma_J)
 -C\sum_{\{a,b\}\subset J,\ |\{a,b\}|=2} e_{ab}G_{cd},\qquad
 e_{ab}={\operatorname{Cov}(X^2,\sigma_a\sigma_b)\over C}.
\]
The subset notation refers to formal positions. Physical coincidences do not delete terms. This is precisely TD6; using a derivative of a normalized Binder ratio, or varying the baseline \(C\), would give a different formula.

There is thus no outstanding M4 proof obstruction for this particular finite zero-field pair direction once the old clock result is adopted. The separate CJN auxiliary-lemma defect neither refutes this result nor gets repaired by it. General-order CJN monotonicity is not used or certified.

## 4. What the existing TD and CH inputs now pay

Retain the actual two-replica allocation \(q_i=\sigma_i\tau_i\), its original even source \(m=E(X^2/C\mid q)\), and the finite observed variables \(Z_i=u_iq_i\), with \(u_i\ge0\). The hypothesis is exactly
\[
 M_{ij}=u_iu_jG_{ij}^2,\quad 0\preceq M\preceq I,\quad
 s_i=F_i^2/C,\quad F_i=\langle X\sigma_i\rangle,\quad
 A=\sum_i u_i^2s_i^2 .
\]
It is an operator normalization on the original overlap covariance, not a trace bound and not a pointwise bound on the random posterior covariance.

TD's exact all-position decomposition is \(L=P+R\), where
\[
 R_J={u_JG_J\over C}\,D_XU_4(J),\qquad
 P_J=u_J\sum_{ab}e_{ab}G_{cd}\bigl(G_J-G_{ab}G_{cd}\bigr).
\]
The six subtractions defining \(L\) are retained before taking any squared norm. GKS and Lebowitz give \(0\le e_{ab}\le2\sqrt{s_as_b}\) and \(0\le P\le S\). Here \(S\) is the sum of the 24 formal oriented four-position chain products. With \(x_i=u_is_i\), the norm of one chain satisfies
\[
 \|T\|_{\rm HS}^2=x^TM^3x\le A,\qquad
 \|S\|_{\rm HS}\le24\sqrt A .
\]
The six endpoint pairs, two internal orders, and two orientations account for all 24 multiplicities even when physical labels coincide. This is the already reviewed TD9–11 argument.

S6 remains a logically separate input. The fully read Sylvester-based repository reconstruction and complete primary-proof review establish, within the same finite zero-field pair-ferromagnetic scope and all repeated sites,
\[
 U_6(X,X,\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0.
\]
Their proof retains all six formal positions in the three-replica charge argument, proves nonnegative coefficients of \(Z^3U_6\), then contracts the two source legs with \(w_xw_y\ge0\). This audit checks that matching and reads the complete repository reconstruction; it does not add another original-primary reading claim. No inaccessible Shlosman proof or normalized-cumulant derivative assertion is substituted for S6.

TD14's generating-function calculation gives
\[
 D_XU_4(J)=U_6(X,X,\sigma_J)
          +2\sum_{a\in J}F_aU_4(X,\sigma_{J\setminus a}).
\]
The two source-factor orderings produce the coefficient two. S6, the all-label four-point pairing bound, and TD's 24-path counting imply \(-R\le2S\). M4 independently gives \(R\le0\). Put \(N=-R\). Then
\[
 0\le N\le2S,\quad 0\le P\le S,\quad
 |L|=|P-N|\le\max(P,N)\le2S .
\]
Thus the existing conditional TD18 becomes, with its inputs actually supplied,
\[
 \boxed{\ \|L\|_{\rm HS}^2\le2304A.\ }
\]
TD20's positive thermal part \(R_+\) is identically zero in this scope. The constant uses the signed subtraction; replacing it by the triangle bound \(P+N\) would needlessly weaken it.

For the actual Gaussian observation \(dO_i=Z_i\,dt+dB_i\), CH13–14 retain the true normalized posterior and prove
\[
 V_m''''(0)=\|L\|_{\rm HS}^2
 +24\operatorname{tr}(M^2H^2)+12\operatorname{tr}(MHMH)-6Q[H,H].
\]
The contraction identity
\[
 Q[H,H]=\operatorname{Var}(Z^THZ)-2\operatorname{tr}(MHMH)
\]
does not assume a favorable sign for overlap fourth cumulants. Positivity of the variance, \(0\preceq M\preceq I\), and \(\|H\|_{\rm HS}^2\le4A\) yield CH14:
\[
 V_m''''(0)\le\|L\|_{\rm HS}^2+192A.
\]
Together with the adopted TD18 this gives the existing TD19 conclusion
\[
 \boxed{\ V_m''''(0)\le2496A.\ }
\]
This is the fourth right derivative; the fourth Taylor coefficient is divided by \(4!\). It is a one-sided upper bound, not an asserted absolute fourth-derivative bound. S6 and CH14 have not disappeared from the dependency graph merely because M4 is now paid.

## 5. Actual critical passage and fixed summable sources

For the specified critical free state, first fix a finite observation set and a finite source support. In finite free boxes containing them, every relevant expression is a finite polynomial or ratio of bounded spin moments. The source normalization stays positive: \(C_\Lambda\ge\sum_xw_x^2>0\). Pass the finite identities, M4, S6, and tensor estimates through the free-box local limit. Interpret \(D_XU_4\) either by its exact TD6 moment expression or by the bounded cylinder tilt \(e^{\lambda X^2}\); these agree. This is not differentiation of an infinite homogeneous critical Gibbs family in all its bulk couplings.

When the limiting observation matrix satisfies \(M\preceq I\), keep those same strengths \(u\) in the inner boxes. GKS gives entrywise \(0\le M_\Lambda\le M\), and \(M_\Lambda\) is already PSD by its covariance representation. For each real vector \(r\),
\[
 r^TM_\Lambda r\le |r|^TM_\Lambda|r|
 \le |r|^TM|r|\le\|r\|^2.
\]
Hence \(M_\Lambda\preceq I\). No Loewner monotonicity \(M_\Lambda\preceq M\) is asserted. Normalization \(C_\Lambda\) converges to the original \(C\); it is held fixed during each model's thermal derivative.

For one fixed nonnegative \(w\in\ell^1\), next truncate the source. Uniformly over spin configurations,
\[
 |X-X_n|\le\sum_{x\notin K_n}w_x\longrightarrow0.
\]
Its moments, \(X^2\), cumulants, and the bounded tilted expectations converge. The original \(C\) stays positive. For finite \(I\), all tensor entries and \(A\) converge while \(M,u\) remain source-independent and fixed. This passes M4, S6, TD18 and TD19. Equivalently the limiting bounded-source tilt has the displayed covariance derivative, with differentiation justified by the deterministic bound on \(|X|\).

The actual critical \(m=E(X^2/C\mid q)\) is bounded for this fixed source. Conditional expectation on the finite observed vector has finitely many bounded values; CH's finite-dimensional posterior differentiation applies to that actual experiment directly. No new full conditional disintegration limit or auxiliary output law is substituted.

Each fixed full-Gaussian lattice source at fixed scale is summable and therefore falls within this passage, provided the stated operator normalization is satisfied. Neither the source bound nor the size of the finite-order Taylor remainder is uniform merely from summability. No exchange of a growing observation window, source scale, thermodynamic limit, and positive-time expansion is justified here.

## 6. Adoption boundary and remaining actual information gap

The precisely paid interface is the source-tensor bound previously isolated as CH16, at zero observation time, with constant 2304, and the corresponding initial derivative upper bound with constant 2496. It is valid for the whole finite class above and for the specified fixed-source critical passages; it does not require a new SQ or small-Binder hypothesis. This is an application of the old theorem plus the already reviewed TD/CH/S6 chain.

M4 concerns the original zero-field single-spin law under a nonnegative pair tilt. A realized Gaussian or binary observation generally produces a different posterior on the allocation, with an actual random denominator and no direct representation as that same zero-field single-spin pair tilt. Applying the clock sign at that posterior would require a new argument. No such argument is claimed.

In particular this audit does not prove a scale-uniform \(V_m(t)\le Ct^2A\) on a nontrivial time interval, a uniform Taylor remainder, control of all connected source tensors, a positive native prediction floor, a thermal-response lower bound, or the non-Gaussian conformal scaling limit. It does not repair general-order CJN monotonicity, establish signs with magnetic fields/pins or signed source weights, or assert monotonicity of a Binder ratio. The existing frozen peer wording that M4 was unproved there is preserved as a historical source-adoption state, not silently edited.

All actions in this task were read-only retrieval, exact-string identity calculation, mathematical reading, and creation of this audit and its source/freeze object as new orphan blobs. No peer file, tree, commit, ref, or Forum entry was changed. No mathematical enumeration or received helper was run.
