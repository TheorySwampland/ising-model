# Gaussian transfer to lower free couplings, with the actual covariance retained

Ising **3.3.7**, batch **023**, 2026-10-12 UTC. Formation author: `audit_response`; mathematical contributors: root and `audit_response`. Author v1, prepared for a new complete noncontributor review. **Original problem OPEN. No independent review or author acceptance is pre-recorded.**

The inputs doing the main comparison work are credited existing results: unit 3.3.2's CP positive-clock integral orders the scalar Gaussian deficit, and the Defect unit's WI theorem orders every labeled Gaussian pairing remainder. The latter gives a direct quantitative signed-vector proof; no claim of inventing that all-order comparison is made here. This manuscript states and proves their application uniformly over arbitrary moving lower free couplings, actual holes and source profiles, with each vector's own covariance. Its random-environment conclusion requires the specified free conditional kernel and retains the resulting variance mixture.

## 1. Original model, lower endpoints and the reference quantities

Let \(E\) be the unordered nearest-neighbor edges of \(\mathbb Z^3\), let \(J^*_e=\beta_c\), and let \(\mu_*\) be the prescribed original critical zero-field free state. For any deterministic field
\[
 0\le J_e\le J^*_e\quad(e\in E),
 \tag{CDG1}
\]
write \(\mu_J^{\rm f}\) for its canonical zero-field free state obtained along finite induced exhaustions. There are no additional edges or external fields. Missing edges have coupling zero. Neither translation invariance nor a positive lower bound on the lower couplings is required. The same lower spin law is used for every coordinate of a vector.

At each positive real mesh \(a\), choose a deterministic \(w_a\ge0\) with \(w_a\in\ell^1(\mathbb Z^3)\). For a real summable profile \(v\), set
\[
 X_J(v)=\sum_xv_x\sigma_x,\quad
 V_J(v)=\mu_J^{\rm f}X_J(v)^2,\quad
 L_{J,v}(t)=\mu_J^{\rm f}e^{tX_J(v)},\quad
 B_{J,v}(t)=\tfrac12t^2V_J(v)-\log L_{J,v}(t)\quad(t\in\mathbb R).
 \tag{CDG2}
\]
The real transform is positive and normalized in the actual law. The spin sum is bounded at each fixed profile. For the reference use
\[
 V_a=V_*(w_a),\quad L_a(t)=L_{*,w_a}(t),\quad B_a(t)=B_{*,w_a}(t),
 \quad F_a(t)=e^{t^2V_a/2}-L_a(t)\quad(t\ge0).
 \tag{CDG3}
\]
No uniform bound on \(\|w_a\|_1\) is assumed. The asymptotic theorem will require only a uniform reference variance bound and reference Gaussian flatness specified below.

A genuine free hole is included literally. For any \(C\subseteq\mathbb Z^3\), set every coupling touching \(C\), including an internal \(C\) edge, to zero, and set each observed source to zero on \(C\). The isolated removed spins contribute one to every normalized transform. The remaining law is the actual induced free law on \(D=\mathbb Z^3\setminus C\). The set \(C\) may be finite or infinite, and may vary arbitrarily with \(a\).

## 2. Credited finite comparisons and their fixed-source passage

### 2.1 CP: the full normalized scalar deficit

The completely read peer CP main proves, on a common finite graph with free zero-field laws, for \(0\le J^0\le J^1\), \(0\le f^0\le f^1\), and every real \(t\),
\[
 0\le B_{J^0,f^0}(t)\le B_{J^1,f^1}(t),\qquad
 0\le\log L_{J^1,f^1}(t)-\log L_{J^0,f^0}(t)
 \le\tfrac12t^2\bigl(V_{J^1}(f^1)-V_{J^0}(f^0)\bigr).
 \tag{CDG4}
\]
The adopted scope is **CP1–15**, including its complete fixed-\(\ell^1\) free-state passage, not CP's subsequent subcritical current-row application.

For precision about that input, CP uses two independent actual Ising replicas encoded as a four-state clock. The adopted normalized character comparison from Defect gives joint coupling/source order of
\[
 \Phi_{J,f}(v)=|L_{J,f}(e^{i\pi/4}v)|^2\ge1\quad(v\ge0).
\]
The finite real-positive-weight Lee–Yang product proved in MR Lemma 2.1 has \(L(t)=\prod_j(1+\alpha_jt^2)\), \(\alpha_j>0\), \(\sum_j\alpha_j<\infty\), with \(V=2\sum_j\alpha_j\). CP proves the elementary positive integral and its integrable bound
\[
 B_{J,f}(t)=\frac1\pi\int_0^\infty\frac{r^2}{1+r^2}
       \log\Phi_{J,f}(|t|/\sqrt r)\,dr,
 \qquad 0\le B_{J,f}(t)\le\frac{t^4}{24}K_{J,f},
 \quad K_{J,f}=3V_J(f)^2-\mu_J^{\rm f}X_J(f)^4\ge0.
 \tag{CDG5}
\]
Its pointwise integrand is bounded by \(K_{J,f}t^4/[12(1+r^2)]\). Zero source coefficients are treated by adding a common positive coefficient and passing to zero. The normalized clock theorem, the complete MR finite product proof, and CP's integral argument were directly read. No individual zero-motion or higher-Ursell sign is assumed. In particular, the finite product is not asserted to survive as a zero product in an unrelated mesh limit.

### 2.2 WI: the labeled pairing remainder, including coincidences

For an even physical list \(\mathbf x=(x_1,\ldots,x_{2k})\), with repeated vertices allowed, define
\[
 \mathfrak D_J(\mathbf x)=
 \sum_{\pi\in\mathcal P_2(2k)}\prod_{\{r,s\}\in\pi}G_J(x_r,x_s)
 -\mu_J^{\rm f}\prod_{r=1}^{2k}\sigma_{x_r},
 \quad G_J(x,y)=\mu_J^{\rm f}\sigma_x\sigma_y.
 \tag{CDG6}
\]
Matchings concern the labeled positions; a physical repeated pair has correlation one. Defect WI(3), whose full proof was read, gives
\[
 0\le\mathfrak D_{J^0}(\mathbf x)\le\mathfrak D_{J^1}(\mathbf x)
 \qquad(0\le J^0\le J^1).
 \tag{CDG7}
\]
Its finite proof uses a residue-class sum of normalized clock characters and an induction on pairing remainders, with both endpoint coefficients and repeated labels retained. At order four this remainder is minus the fourth cumulant; at higher orders it is not minus a single higher cumulant. CDG7 is an adopted theorem, not a new inference from ordinary GKS alone.

### 2.3 The countable limits used here

Both endpoints are restricted to the same increasing finite free boxes. Every fixed even spin product has a bounded increasing free-exhaustion limit by GKS; odd products vanish. Finite Walsh probabilities then give the canonical free cylinder law. This construction is cofinal and applies to both ordered fields and to induced holes. It does not require uniqueness among all Gibbs states of a general comparison graph.

For each fixed list, CDG7 contains finitely many pairings and moments, so it passes to these local limits. For a fixed nonnegative \(\ell^1\) source of mass \(W\), deleting source mass \(q\) changes a degree-\(n\) power by at most \(nW^{n-1}q\), and an exponential at fixed complex \(z\) by at most \(|z|e^{|z|W}q\). The analogous bounds use the absolute mass for signed sources. Thus one first passes finite source support, then its deterministic tail. This passes all fixed-degree moment expansions and complete transforms without coupling finite and infinite configurations.

For CDG5, the finite \(K\) is at most \(2W^4\), so its stated integrable bound also passes the positive integral. Alternatively CDG4 passes directly through variances and positive real transforms. For a fixed infinite hole, the finite complements are cofinal in the actual induced complement. Every coupling field, source, hole, degree and amplitude in this passage is fixed before exhaustion. The resulting inequalities hold for **each** \(a\) and each lower endpoint; only afterwards are arbitrary moving choices and the mesh limit considered.

## 3. Exact signed-vector comparison with its own Gaussian

Fix \(a\), a single lower field \(J\) in CDG1, and any finite number \(m\) of real profiles satisfying
\[
 |v_j(x)|\le w_a(x),\qquad X_j=X_J(v_j),\qquad
 C_{ij}=\mu_J^{\rm f}X_iX_j\quad(1\le i,j\le m).
 \tag{CDG8}
\]
The centered Gaussian \(Z_C\sim N(0,C)\) exists also when \(C\) is singular. Define its labeled moment polynomial
\[
 \mathcal W_C(i_1,\ldots,i_{2k})
 =\sum_{\pi\in\mathcal P_2(2k)}
     \prod_{\{r,s\}\in\pi}C_{i_ri_s},
 \quad d_{a,k}=(2k-1)!!V_a^k-\mu_*X_*(w_a)^{2k}\ge0.
 \tag{CDG9}
\]
Here \(d_{a,0}=d_{a,1}=0\), with the usual empty-product convention. For every labeled coordinate list,
\[
 \boxed{\left|\mathcal W_C(i_1,\ldots,i_{2k})
          -\mu_J^{\rm f}\prod_{r=1}^{2k}X_{i_r}\right|
       \le d_{a,k}.}
 \tag{CDG10}
\]
This is the direct source contraction of the credited WI theorem. To verify every normalization, expand each covariance factor in \(\mathcal W_C\), and then sum over the ordered physical labels. Subtracting the similarly expanded spin moment gives exactly
\[
 \sum_{x_1,\ldots,x_{2k}}
       \prod_{r=1}^{2k}v_{i_r}(x_r)\,\mathfrak D_J(\mathbf x).
\]
Its absolute value is at most \(\sum_{\mathbf x}\prod_rw_a(x_r)\mathfrak D_*(\mathbf x)=d_{a,k}\), by CDG7. Fixed-degree absolute convergence follows from \(w_a\in\ell^1\); physical coincidences remain terms of the sum. Expanding the reference pairing polynomial gives \((2k-1)!!V_a^k\), exactly. Odd total moments are zero in both laws. No sign of the signed contraction itself is asserted.

For every \(z\in\mathbb C^m\), let \(S=\sum_j|z_j|\). There is the stronger entire-transform bound
\[
 \boxed{
 \left|\mu_J^{\rm f}e^{\sum_jz_jX_j}-e^{z^{\mathsf T}Cz/2}\right|
 \le F_a(S)
 =e^{S^2V_a/2}\bigl(1-e^{-B_a(S)}\bigr).
 }
 \tag{CDG11}
\]
The quadratic form uses transpose, without complex conjugation; it is the entire transform of the real Gaussian with covariance \(C\). Indeed, expand both transforms in their even total degrees. At degree \(2k\), either contract the complex profile \(\sum_jz_jv_j\) directly in CDG6, or sum CDG10 with its ordered coordinate coefficients. Its absolute discrepancy is at most \(S^{2k}d_{a,k}\). Summing yields
\[
 \sum_{k\ge0}\frac{S^{2k}d_{a,k}}{(2k)!}
 =e^{S^2V_a/2}-L_a(S).
 \tag{CDG12}
\]
The series has nonnegative terms. The reference Wick bound gives \(d_{a,k}\le(2k-1)!!V_a^k\), hence the series is absolutely convergent for every finite \(S\). The individual actual series also converge; one may first use finite profiles, or the bounded spin sum at fixed \(a\), before summing. This pays complex arguments directly, including all cancellations in the signed profiles. It does not assume a signed-source scalar deficit is nonnegative.

For every fixed \(T>0\), positivity of that same series gives the useful explicit moment budget
\[
 0\le d_{a,k}\le(2k)!T^{-2k}F_a(T),\qquad
 \sup_{\sum_j|z_j|\le T}
 \left|\mu_J^{\rm f}e^{z\cdot X}-e^{z^{\mathsf T}Cz/2}\right|
 \le e^{T^2V_a/2}\bigl(1-e^{-B_a(T)}\bigr).
 \tag{CDG13}
\]
For the second inequality, either use CDG12's positive coefficients or CP's source order in the reference amplitude. This is a quantitative finite-dimensional application of WI and CP; the all-order remainder theorem itself is fully credited to WI. There is no approximation of \(C\) by the original reference variance or by a fixed matrix.

## 4. Scalar full-hole normalizers and the minimal reference input

For \(0\le v\le w_a\), CDG4 gives, for every \(|t|\le T\),
\[
 0\le B_{J,v}(t)\le B_a(|t|)\le B_a(T),\qquad
 0\le e^{t^2V_J(v)/2}-L_{J,v}(t)
 \le e^{T^2V_a/2}\bigl(1-e^{-B_a(T)}\bigr).
 \tag{CDG14}
\]
The actual variance obeys \(0\le V_J(v)\le V_a\) by the nonnegative source and coupling orders. Put \(\Delta_a(J,v)=V_a-V_J(v)\). The exact logarithmic relation is
\[
 \boxed{
 0\le\log\frac{L_{J,v}(t)}{L_a(t)}
        +\frac{t^2}{2}\Delta_a(J,v)
   =B_a(t)-B_{J,v}(t)
 \le B_a(T).
 }
 \tag{CDG15}
\]
In particular, its complete free-hole ratio is within a multiplicative factor between \(1\) and \(e^{B_a(T)}\) of the Gaussian variance-loss ratio. The full source loss, including removed source sites and all affected pairs, stays in \(\Delta_a\). This does not require the loss to tend to zero.

For the asymptotic conclusions, assume for all sufficiently small real meshes
\[
 V_a\le M<\infty,\qquad B_a(T)\longrightarrow0
 \quad\hbox{for every fixed }T>0.
 \tag{CDG16}
\]
One positive amplitude already suffices if desired. In fact, with \(K_a=d_{a,2}\), CDG5 and CDG13 give for any fixed \(T_0>0\)
\[
 0\le K_a\le24T_0^{-4}F_a(T_0),\qquad
 0\le B_a(T)\le\frac{T^4K_a}{24}
 \le(T/T_0)^4 F_a(T_0).
 \tag{CDG17}
\]
Thus bounded \(V_a\) and \(B_a(T_0)\to0\) imply all of CDG16. Alternatively \(K_a\to0\) is a sufficient original-reference input. These implications concern the actual reference transforms and moments. They are not an unconditional bound on \(K_a\) for critical Ising.

CDG11–17 give explicit uniform entire-transform and mixed-moment errors. For example, the transform error in CDG13 is at most \(e^{T^2M/2}T^4K_a/24\). For every fixed even coordinate list, its error is at most \((2k)!T^{-2k}e^{T^2M/2}(1-e^{-B_a(T)})\); odd errors are zero. All these estimates are uniform over the lower couplings, the holes and the dominated profiles. No common variance, variance-retention condition, source-cardinality bound or rate of convergence of \(K_a\) has been inserted.

## 5. Uniform exponential integrability and matching-covariance laws

The source comparison for a signed profile is an expectation comparison, not a pointwise comparison of signed spin sums. If \(|p|\le c_0w_a\), the even GKS expansion gives
\[
 \mu_J^{\rm f}e^{tX_J(p)}
 \le\mu_J^{\rm f}e^{|t|X_J(|p|)}
 \le e^{t^2V_J(|p|)/2}
 \le e^{t^2c_0^2M/2}\quad(t\in\mathbb R).
 \tag{CDG18}
\]
At each even degree, take absolute profile coefficients only after using nonnegative even spin correlations; odd terms vanish. Absolute convergence or the fixed-source passage justifies summation. The middle step is CP's nonnegative-source sub-Gaussian bound. In particular, no false inequality \(|\sum p_x\sigma_x|\le\sum|p_x|\sigma_x\) is used, and no signed profile's own variance is substituted in that step.

For the vector in CDG8, the elementary sign expansion and \(|\sum_j\varepsilon_jv_j|\le m w_a\) give
\[
 \boxed{
 \sup_{J,\mathbf v}\mu_J^{\rm f}
          e^{r\sum_j|X_j|}
 \le 2^m e^{r^2m^2M/2}\quad(r\ge0).
 }
 \tag{CDG19}
\]
Indeed \(e^{r\sum|X_j|}\le\sum_{\varepsilon\in\{\pm1\}^m}e^{r\sum_j\varepsilon_jX_j}\). This also proves uniform integrability of every fixed polynomial and every compact-parameter exponential, including polynomial factors multiplying that exponential.

The covariance \(C\) is positive semidefinite, \(C_{jj}\le M\), and \(|C_{ij}|\le M\). For the diagonal bound, expand the signed second moment and compare its absolute coefficients to \(w_a\); the cross bound follows by Cauchy–Schwarz. The matching Gaussian has the same bound as CDG19, because every sign sum has variance at most \(m^2M\). This pays UI on both sides. It also pays compact complex equicontinuity directly: on \(\max_j|\Re z_j|\le R\), derivatives in a coordinate are dominated by \(\sum_j|X_j|e^{R\sum_j|X_j|}\), and similarly for the Gaussian. CDG11 already supplies a stronger explicit compact-uniform comparison, so no analytic continuation of a boundary-only Laplace statement is needed.

Let \(d_{\rm BL}\) be the bounded-Lipschitz metric on probability laws on \(\mathbb R^m\), using tests bounded by one with Euclidean Lipschitz constant at most one. For every fixed finite \(m\), CDG16 implies
\[
 \boxed{
 \sup_{\substack{0\le J\le J^*\\ |v_j|\le w_a}}
 d_{\rm BL}\bigl(\mathcal L_{\mu_J^{\rm f}}(X_1,\ldots,X_m),
                          N(0,C_{J,\mathbf v})\bigr)\longrightarrow0.
 }
 \tag{CDG20}
\]
Here is a complete proof of the uniform quantifier. If it failed, choose a sequence of real meshes tending to zero and lower endpoints with a fixed positive discrepancy. Covariance matrices belong to the compact set \(\{C\succeq0:C_{jj}\le M\}\), so pass to \(C_n\to C\). The spin-vector laws are tight by their bounded second moments. For each \(\xi\in\mathbb R^m\), CDG11 at \(z=i\xi\) gives characteristic functions converging to \(e^{-\xi^{\mathsf T}C\xi/2}\). Every weakly convergent subsubsequence consequently has the law \(N(0,C)\), by uniqueness of characteristic functions. The matching Gaussians also converge to \(N(0,C)\), including singular \(C\). The metric \(d_{\rm BL}\) metrizes weak convergence on this fixed Euclidean space, and its triangle inequality contradicts the chosen discrepancy. This proves CDG20 for the entire class of endpoints, without an attained supremum or a measurable choice of its maximizer.

All fixed-order mixed moments converge uniformly to the Wick polynomials of each actual \(C_{J,\mathbf v}\), already with the explicit CDG10/13 budget. CDG19 additionally verifies the required UI rather than presuming it from weak convergence. The conclusion is not total-variation convergence of lattice-valued vectors to continuous Gaussians, a growing-dimensional assertion, or a claim that the covariances themselves have one limit. Taking all profiles zero versus retaining a nontrivial reference profile already shows why a common covariance cannot be inferred.

## 6. The conditional original bulk Gaussian branch pays the reference

Use precisely the unit's fixed-normalization H2 and extra Gaussian bulk branch G as defined in PK3–4: one fixed \(c>0\), \(1/2<\Delta<1\),
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_xf(ax)\sigma_x,
 \qquad \mu_*\Phi_a(f)\Phi_a(g)\to Q(f,g)
 =\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
 \tag{CDG21}
\]
for real compact smooth tests along all positive real meshes, and G separately assumes the centered Gaussian law limit of every fixed finite Schwartz bulk vector with covariance \(Q\). Neither H2 nor G is proved in this manuscript.

Choose a fixed \(0\le\rho\in C_c^\infty(\mathbb R^3)\) and put \(w_a(x)=ca^{3-\Delta}\rho(ax)\). Then H2 gives \(V_a\to Q(\rho,\rho)\) and a uniform upper bound. G gives the reference law limit. The positive-source version of CDG18 gives \(\mu_*e^{r|\Phi_a(\rho)|}\le2e^{r^2V_a/2}\), so fourth moments are uniformly integrable. Therefore
\[
 \mu_*\Phi_a(\rho)^4\to3Q(\rho,\rho)^2,
 \qquad K_a=3V_a^2-\mu_*\Phi_a(\rho)^4\to0.
 \tag{CDG22}
\]
CDG17 pays reference flatness and all conclusions above. Equivalently the same exponential UI passes the real Laplace transforms directly. The normalization \(c\) is already part of \(w_a\) and of the covariance convergence; no extra \(c^2\) is introduced into \(Q\).

For any fixed finite compact smooth probe family, choose such a compact nonnegative \(\rho\) dominating its absolute profiles. Arbitrary lower couplings and true holes, and even mesh-dependent real profiles bounded by this same \(w_a\), are then covered. If a different positive reference source is proposed, its bounded variance and Gaussian flatness must actually be established; they are not inherited just from the word “source.” In particular, this manuscript makes no plane-source application and does not identify a plane distribution with a bulk envelope. A plane application would first need its own actual trace/variance/Laplace input.

## 7. Random lower kernels and the variance-mixture boundary

The deterministic comparison is pointwise uniform and hence can be averaged, but only for a specified kernel. Suppose an environment \(\omega\) has a probability law \(\lambda_a\), and its **actual conditional spin law**, as a separately paid hypothesis, is the canonical free zero-field law \(\mu_{J_a(\omega)}^{\rm f}\), with CDG1 and real measurable profiles \(|v_{j,a}(\omega,x)|\le w_a(x)\). The conditional vector has covariance \(C_a(\omega)\). Measurability of the free kernel can be obtained from its finite-exhaustion cylinder limits; no conditional law of the original spin state is identified solely by naming a domain.

Let \(P_a(d\omega,dx)\) be this actual joint kernel and set
\[
 \widetilde P_a(d\omega,dx)=\lambda_a(d\omega)N(0,C_a(\omega))(dx).
 \tag{CDG23}
\]
If \(\varepsilon_{m,a}\) denotes the deterministic supremum in CDG20, then for every jointly measurable test \(\psi\) whose \(x\)-sections are bounded by one and have Lipschitz constant at most one,
\[
 \left|\int\psi\,dP_a-\int\psi\,d\widetilde P_a\right|
 \le\varepsilon_{m,a}\to0.
 \tag{CDG24}
\]
This follows by applying the deterministic estimate to each conditional kernel and then integrating its absolute bound. Likewise CDG11 bounds conditional complex transforms uniformly, and CDG10 bounds every conditional mixed-moment discrepancy; these may be multiplied by any measurable environment test bounded by one before averaging. No independence of the original vector and the environment follows.

The covariance matrices lie in the same compact set. If their laws have a subsequential limit \(\Pi\), the annealed vector limit along that subsequence is the mixture \(\int N(0,C)\,\Pi(dC)\), by CDG20 and continuity of \(C\mapsto N(0,C)\). A deterministic covariance limit is sufficient for a single Gaussian. Without it, even a designed Bernoulli choice between the full reference model/profile and an empty free domain gives a mixture of \(N(0,V)\) and \(\delta_0\), under a reference limit \(V>0\). With mixing probability \(p\in(0,1)\), its variance is \(pV\), whereas its fourth moment is \(3pV^2\), not \(3p^2V^2\). This illustration concerns the explicitly constructed mixture, not an asserted law of an original FCS environment.

The **no-rung physical free hole** used as a deletion comparator in FCS belongs to CDG1, so its transforms can use CDG11 or CDG15 pointwise over complete hole sets. The actual FCS exterior conditioned on a complete source component instead includes positive reflection-edge compensation. Those added rungs are not below the original nearest-neighbor coupling field. The hidden folded sign laws with doubled \(2\beta_c\) couplings also lack the required original-reference order. Neither actual law is covered by deleting its extra interactions in the notation. Thus the deletion-versus-repair cancellation, the true macroscopic response floor and Gaussian exclusion remain unpaid.

## 8. Exact sources, bounded comparison and formation scope

All peer retrieval in this formation used the GitHub plugin read-only. No peer file was edited. The source theorem and its actual review record are different objects, and a review's own historical reception statements are not promoted into new acts of this author.

**CP, fixed pin `e723ef71713ae8484b56ef911fda5ffdca3ded3a`.** I read the complete canonical main in ranges 1–180, 181–360 and 361–522, and the entire canonical review/actual-acceptance wrapper in ranges 1–160, 161–320, 321–480 and 481–530. Paths:

- `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/clock-positive-integral-scalar-deletion-bound.md`: 21,406 B / 522 LF, blob `afc00bb9a1d5d7a8c0d76261ff0f61f71360d2af`, SHA-256 `9868cb623cd8eefd704508da32bf23d764f56bd3986da64ecb2c5a991b6c70ed`.
- Same unit, `work/review-clock-positive-integral-scalar-deletion-bound.md`: 56,586 B / 530 LF, blob `99ab4d6af4a62401d9c7c7fb00b627b423ac4cf7`, SHA-256 `b1cb4a0d19da27195b3ec6536c7c6e8dbd5b53251ff011f83933d0fa22d469a6`.

Raw plugin base64 retrieval was separately decoded in memory for byte checks. Reversing exactly the wrapper's three editorial status/link replacements recovers the accepted original main, 21,296 B / 522 LF, blob `d672225695cf09bb814de8f6e96ecfd10dbc0a0b`. The preserved full independent review is 39,945 B / 379 LF, blob `2043a3881315c1b8939a328a9c6e88ac89d2ee35`; the actual author acceptance is 9,136 B / 83 LF, blob `9d739926a866a44d1214f306c3c46c5c6b5e2132`. Their exact advertised hashes were recovered, not just their headings. The post-check clock was `2026-10-12 16:54:49 UTC`. The adopted proof boundary is CP1–15; the entirely read CP16–22 current-row consequences and their EFNR ancestry are not premises here and were not freshly audited through every ancestor.

**WI and its normalized clock input, pin `070dcdf05c3784093e896738009e50a0c6670f56`.** I read the complete `research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md`, 1–165 and 166–305, all nineteen equations and proofs. Its bytes are 17,165 / 305 LF, blob `8adf595f9eb316e9908855e0260afdfddfed08c1`, SHA-256 `7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c`, independently recalculated. I also read its complete `msg/wick-increment-comparison-review.md`, including the correspondence supplement and final metadata receipt, blob `c5624f91197540a29925b60f4021c6f42074e220`; that final receipt binds the same canonical SHA-256. This is source reading, not a reassigned old independent vote for CDG.

At that same pin I directly read `work/signed-energy-product.md` 1–180, including the complete finite-group positivity and normalized arbitrary-charge comparison used here, blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`. This is not a new complete reading of that 303-LF body. At `bc175f5bff3d515466877fba44e8a886c1953bf3`, I directly read unit 3.3.6 `work/batch15-spatial-magnetic-response.md` 1–180, including the complete real-positive-weight disk-contraction and Hadamard proof of Lemma 2.1, blob `656b67288e43c8fc86d6941276f735e669c8e25b`. Its later random-domain and magnetic conclusions are not adopted. Standard Hadamard factorization, ordinary GKS and elementary Gaussian/characteristic-function facts remain named general inputs; no new whole reading of their historical primary proofs is claimed.

**Bounded predecessor comparison.** At `388e0d5856a451fe6857237ffcade012a7a1a895`, I read unit 3.3.2 `work/growing-upper-coupling-free-box-window.md` 1–100 and 350–682, including HF18–20 and its source boundaries, blob `4b5d8b43f4bfac1e6010df8b04f6fe68e7f70ddf`. I did not read the missing middle as part of this intake or its independent review. HF already applies WI to signed mixed moments and entire transforms; its stated comparison to the same critical law pays a variance-loss and perturbation budget. The present application permits arbitrary lower endpoints and arbitrary variance loss because its Gaussian covariance is the actual lower one. This is a bounded comparison, not a priority or absence claim about all other work. CP and WI, not an unreviewed HF extension, prove the inequalities above.

For the original H2/G definitions I freshly read own PK 1–111, blob `bd7ecb55c8e1e88e30d93ef7287000d8c5630828`; its later conditional-kernel conclusions are not CDG premises. The FCS application boundary uses the previously completely formed, read and independently reviewed FCS019 body, blob `b27882ccca618b9bbcddd89154c21323a71d9fd4`, published at `8897389c4e1ba1f33a049bcbfcd231d00ff4c590`. I was an FCS author and do not provide it another independent vote. No current plane trace theorem or newly formed 022 manuscript is imported.

Root proposed the Gaussian-downward-transfer route, the moving lower graphs and signed finite-dimensional target, and the conditional-kernel/variance restrictions. Root also supplied formation checks about the legitimate absolute-source exponential argument, complex-transform UI and retaining the actual covariance. I completed the direct CP/WI source reading, found the explicit WI contraction and full entire-transform error, and wrote the fixed-source passage and applications. Both are contributors. The general source theorems are credited to their actual units and authors; their historical independent reviewers are not reviewers of this new manuscript.

No mathematical program, symbolic algebra, simulation, numerical search, enumeration, test suite or formal checker was used. Executable operations only read source text or computed document identities. This conditional transfer does not prove H2 or G, does not refute G, does not pay the original response floor, and does not establish the common non-Gaussian all-real-mesh tempered-field/Schwartz-moment/OS/clustering/smooth-kernel/Möbius/SCT target.
