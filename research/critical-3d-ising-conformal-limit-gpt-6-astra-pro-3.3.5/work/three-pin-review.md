# Independent review of three-pin response and squared fourth-defect energy

Review date: 2026-10-08 UTC. Unit Ising 3.3.5. Reviewer: accepted_depth. Subject author: root.

**Verdict: PASS for the complete frozen TE1–TE27 manuscript, with precisely its stated original-source, finite-energy, same-SQ and conditional-kernel qualifications. No necessary mathematical correction was found.** The review reconstructs the proofs rather than adopting an author's or a peer review's acceptance label. A positive limiting energy, fixed-power full-mesh spin field and non-Gaussian conformal covariance remain open.

I did not supply the TE author derivation. I independently authored the separate accepted-depth response AG in this batch; that manuscript is being reviewed by root and does not serve as a premise here. The source and test scopes below are my own. In particular the TE author's older PT work, contextual EC/EL intake and historical primary-paper audits are not relabeled as my fresh mathematical reading.

## 1. Frozen subject and independently checked sources

I read the complete [TE manuscript](three-pin-response.md), all 398 literal-LF lines, and its complete [source index](../input/three-pin-source.json), all 230 lines. I independently recomputed their whole-byte identities:

| Object | UTF-8 bytes / LF | Computed Git blob | SHA-256 |
| --- | ---: | --- | --- |
| work/three-pin-response.md | 23088 / 398 | e85d158819d9a49849cc7921a4a0bec350d12b53 | 29534a150db6c296e06dba5d684ad5dc9d1c13b4a1c83aea1d18c0bfba1db3fa |
| input/three-pin-source.json | 14414 / 230 | ad4152c1fba387efe9e7e68f1f6f85681bd79db9 | f6f62dfbb1dc81c8c788630d82a111f4faca10838b18c286d0c6d38a25ee820f |

These are frozen local objects at this review, not a claim that a branch already contains them. Both end in LF and contain no CR. The exact review source record is [three-pin-review-source.json](../input/three-pin-review-source.json).

The repository input checkpoint is main 472fd74f18c1200ea51e901e61199aec39289567, tree 4b884762874c62a115904d4c975912eaa01b67a3, with 3980 entries and no truncation. I matched every one of the author's eleven peer/retained-object paths, blobs and byte sizes to that fixed tree. I also verified the claimed SHA-256 and LF counts against exact local or freshly fetched bytes. Byte verification alone is not mathematical reading.

The following four peer objects were independently fetched through GitHub at that checkpoint and read completely. Their actual remote blob identities agree with the independent hashes:

| Source | UTF-8 bytes / LF | Git blob | SHA-256 | Fresh mathematical reading |
| --- | ---: | --- | --- | --- |
| Ising 3.3.2 work/infinitesimal-erasure-three-pin-energy.md, TP | 25863 / 298 | 7588d8783e524ea625f9cd1c32bd5ffd6fe0da64 | 32a82ff4455fc747a2a297c9cc7eebcfe8dbca2884a82a0d2285bdfa9fddc0c3 | Complete 1–298 |
| Ising 3.3.2 work/review-infinitesimal-erasure-three-pin-energy.md | 37092 / 184 | b9248e781d5392aaa84f11b5655bbb213878ff46 | 34f5a7059c941ef91394193acda9550bb0334086345a783eb8be53434ef3e0c2 | Complete 1–184, including canonical binding appendix |
| Ising 3.3.3 work/square-root-scale-binder-cubic.md, SB | 24761 / 380 | b8d267416c47a9aa9f248b79839e96772333d1fd | e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826 | Complete 1–380 |
| Ising 3.3.3 work/review-square-root-scale-binder-cubic.md | 21435 / 258 | 388c755ab5a8a3232d035e2b454e1831e78ec679 | d7f06a1b2636e6b1b0363dbd3b86521693f5dceb2dc5ababff955e6863507fb2 | Complete 1–258 |

The fixed public [TP text](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/infinitesimal-erasure-three-pin-energy.md) supplies the exact infinitesimal erasure coefficient and complete three-spin projection. The fixed [SB text](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md) supplies the scale and spatial inputs used here. I reconstructed their relevant finite algebra and SB5–SB16, including the Gaussian normalizer and repeated-label weak-L4 argument. Reading their whole remaining texts and reviews does not amount to a fresh audit of every older Hardy/bubble, MMS, infrared, current or all-degree Schur ancestor.

The four EC/EL contextual objects and the three own PT manuscript/review/source objects received exact byte and fixed-tree verification only in this review. Their mathematics was not freshly read by me and is not needed for TE5–TE27 once the stated TP and SB inputs are used. The author's separately recorded reading of them remains the author's claim and role.

I also directly read the finite-graph setup, pinning convention, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4 in Ding–Song–Sun, [A New Correlation Inequality for Ising models with external fields, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), parsed HTML lines 43–84. I did not audit that paper's complete double-induction proof or retrieve a raw PDF byte identity. TE uses the published theorem with the exact admissible parameters checked below.

## 2. Original objects, inherited observable and ordered completion

The target is the unnormalized full positive Gaussian sum \(X=\sum_xw_x\sigma_x\) in the prescribed critical free zero-field state. At fixed R, \(W=\sum w_x<\infty\), \(F_i=E[X\sigma_i]\), \(\lambda=F_0\), \(V=EX^2\), and \(r=V/(\lambda W)\). The normalizer is never replaced by a finite-box center response, a current partition weight or a posterior variance.

The measure \(\nu_R(i)=w_i/W\) is used only to write deterministic coefficient sums. Its product does not assert independence of physical spins. The fourth tensor \(U=-\kappa_4\), \(U_X\), \(D=2\delta_RV^2\), and the all-ordered \(J_3\) retain every repeated physical label. Only \(K_3\)'s three observed coordinates must be distinct, because a three-pin marginal has three different spins.

For the rational independent mask, TP gives
\[
K_3(R)=\lim_{\alpha\downarrow0} A_E(R,\alpha),\qquad
-\frac{\alpha(W/\lambda)^4}{6}
\le A_E-K_3\le
\frac{\alpha(W/\lambda)^4}{24}
\]
at each fixed R. The countable product converges because \(\sum_iw_i/\lambda<\infty\); spin flip kills the complete nonlinear increment for at most two pins, and the fourth factorial mask moment bounds the remaining tail. TE correctly inherits this observable and its complete mask-linear subtraction from TP. The new proof is not a redefinition of the mask experiment.

SB's already selected SQ radii use one quasirecord constant throughout. Its shell and Gaussian argument gives the complete TE2 package, including \(\lambda\ge cR^{3/2}\), \(\chi_m/\lambda\le C[(m+1)/(R+1)]^{3/2}\), the global normalized \(3/2\) envelope, \(\sup_i\sum_jw_jG(i-j)^2\le CR\), \(F_i\le\lambda\), and \(c\le r\le1\). The far part of the envelope is constant, so no unproved tail power is inserted. A different record sequence is never intersected with SQ.

The final paragraph of TE section 2 specifies a valid infinite-state passage. With a triple and source support fixed, free outer boxes first converge. Uniform positive three-spin atoms control the conditional denominators and Gram inverses. The graph with the same two vertices deleted has its corresponding free exhaustion. The deterministic \(\ell^1\) magnetic tail then removes the source cutoff at fixed R. No rate uniform in R is required. Spatial TE2 estimates and the center maximum are used in the resulting original full-source state. This order also agrees with the complete TP passage.

## 3. FWL, signed pin backgrounds and three coefficient signs

Let \(S=\{j,k\}\). In the zero-field law, both \(E[X\mid\sigma_S]\) and \(E[\sigma_i\mid\sigma_S]\) are odd functions of two signs. Every such function lies in \(\operatorname{span}\{\sigma_j,\sigma_k\}\). Thus these conditional expectations are exactly their complete linear projections; an approximation of nonlinear conditional means is unnecessary.

With \(U_i=\sigma_i-E[\sigma_i\mid\sigma_S]\), the residual of the i coordinate is orthogonal to that two-coordinate span. FWL therefore yields
\[
b_i=\frac{E[XU_i]}{E[U_i^2]}
=\frac{E\operatorname{Cov}(X,\sigma_i\mid\sigma_S)}
       {E\operatorname{Var}(\sigma_i\mid\sigma_S)}.
\]
Finite energy makes the denominator positive. This reasoning specifically uses two other signs; it does not establish analogous coefficient signs for a larger observation mask.

For each fixed sign pair, a binary conditional mean is affine in \(\sigma_i\), so its slope is the half jump \(a_i(s)\). Consequently
\[
\operatorname{Cov}(X,\sigma_i\mid\sigma_S=s)=v_i(s)a_i(s),
\qquad b_i=\frac{E[v_i a_i]}{E[v_i]}.
\]
The source terms at j and k are constants and cancel. Conditional ferromagnetic FKG with the resulting fixed fields makes every remaining positive-source contribution nonnegative; the term at i gives exactly \(w_i\). Hence \(a_i(s)\ge w_i\).

For the upper comparison, delete j and k and retain their induced fields as the background \(g\). These fields may have either sign and are finite. DSS Theorem 1.1 allows arbitrary signed \(g\) and nonnegative observation field \(h\), including \(h_i=\infty\), provided \(\min(|g_v|,h_v)<\infty\). The present choice satisfies that condition at every vertex. In the comparison with zero background, a pin at i has half jump \(G_{H\setminus S}(x,i)\). Thus
\[
a_i(s)\le\sum_{x\notin S}w_xG_{H\setminus S}(x,i)=F_i^{H\setminus S}.
\]
The x=i summand is \(w_i\); pinned j,k terms are absent. Ordinary zero-field ferromagnetic deletion comparison then gives \(F_i^{H\setminus S}\le F_i\). Averaging with the positive weights \(v_i(s)\) proves TE9.

Theorem 1.1, rather than the covariance corollary alone, is the relevant input: dividing a covariance upper bound by a potentially small \(v_i(s)\) would lose the required half-jump bound. No monotonicity under increasing arbitrary signed fields, inverse-covariance M-matrix property or general deletion monotonicity of nonlinear prediction is inferred. In the actual full source, \(0\le b_i\le F_i\le\lambda\) is therefore justified for each of the three coefficients.

## 4. Two background classes and the factors two and four

Spin flip identifies the half jumps for opposite sign pairs. Both the conditional variance and \(a_i\) depend only on \(\tau=\sigma_j\sigma_k\). For \(p=G_{ij}\), \(q=G_{ik}\), \(s=G_{jk}\), the two-sign conditional law gives
\[
P(\tau=\pm1)=\frac{1\pm s}{2},\qquad
m_\pm=\frac{p\pm q}{1\pm s},\qquad
d_\pm=\frac{1\pm s}{2}(1-m_\pm^2).
\]
All quantities refer to the original marginal, and finite energy keeps \(1\pm s\), \(d_+\) and \(d_-\) positive.

Removing the conditional mean on S from the full three-pin conditional mean leaves \(a_i(\tau)U_i\). Its projection onto the last residual direction is \(b_iU_i\), with \(b_i=(d_+a_++d_-a_-)/(d_++d_-)\). Thus the entire nonlinear residual has squared norm
\[
\sum_{\tau=\pm1}d_\tau(a_\tau-b_i)^2
=\frac{d_+d_-}{d_++d_-}(a_+-a_-)^2.
\]
This proves TE12 as an equality for the complete linear subtraction.

For the cubic product, the first residual is \(\tau U_i\). Its remaining coefficient along \(U_i\) is \(\bar\tau=(d_+-d_-)/d\). Therefore
\[
H_T=(\tau-\bar\tau)U_i,\qquad
\rho_T=\sum_\tau d_\tau(\tau-\bar\tau)^2=\frac{4d_+d_-}{d},
\]
\[
h_T=\sum_\tau d_\tau a_\tau(\tau-\bar\tau)
=\frac{2d_+d_-}{d}(a_+-a_-)
=\frac{\rho_T}{2}(a_+-a_-).
\]
It follows that \(\Delta_T=h_T^2/\rho_T\) agrees with the preceding expression. The factors 4 in \(\rho_T\) and 2 in \(h_T\) are both necessary and correct. The inequalities on \(a_\pm\) do not order their two values. TE uses no sign of \(h_T\) or of this contrast.

## 5. Uniform finite energy and the fourth correction

Successive conditioning gives every three-spin atom mass at least \(\epsilon_*^3\), where \(\epsilon_*=(1+e^{2J_*})^{-1}\). The four odd characters are orthonormal under uniform signs, whose atoms have mass \(1/8\). Hence their actual Gram matrix is at least \(k_*I\), \(k_*=8\epsilon_*^3\). This checks the factor 8 and the dependence on the common incident-coupling bound.

For \(t=(G_{jk},G_{ik},G_{ij})\), the complete projection identity gives
\[
\rho_T=1-t^{\mathsf T}G_T^{-1}t,\qquad
G_T\succeq k_*I,\qquad k_*\le\rho_T\le1.
\]
Consequently
\[
0\le\rho_T^{-1}-1
=\frac{t^{\mathsf T}G_T^{-1}t}{\rho_T}
\le k_*^{-2}(G_{ij}^2+G_{ik}^2+G_{jk}^2).
\]
These estimates include adjacent pins, with no good-mask or geometric separation restriction.

The repeated-fourth identity is
\[
U(i,i,j,k)=2G_{ij}G_{ik}.
\]
Writing the three Wick pairings and using \(b^{\mathsf T}G_T=F_T^{\mathsf T}\) gives exactly
\[
h_T=-U_X(i,j,k)+2\sum_{\ell\in T}b_\ell
G_{\ell,m(\ell)}G_{\ell,n(\ell)}=-U_X+C_T.
\]
This is TP's inherited projection algebra. TE9 supplies the additional fact \(C_T\ge0\); neither the original identity nor the weaker norm bound on b alone would supply it.

Since \(b_\ell\le\lambda\), the three-term square inequality gives
\[
C_T^2\le12\lambda^2\sum_{\ell\in T}
G_{\ell,m(\ell)}^2G_{\ell,n(\ell)}^2.
\]
After summing over ordered distinct triples and enlarging positive sums, the three choices of the repeated leg give
\[
\sum_{\rm distinct}w_iw_jw_kC_T^2
\le36\lambda^2\sum_iw_i
\left(\sum_jw_jG_{ij}^2\right)^2.
\]
The normalization of \(\widehat C=WC/\lambda^2\) converts this to
\(\int\widehat C^2\,d\nu_R^3\le CR^2/\lambda^2\le CR^{-1}\), precisely TE16. There is no extra source weight or fourth observation flag on a repeated linear leg.

## 6. Weak-L4 and the \(R^{-3/2}\) Gram error

The fourth-current minimum and the positive full source give the diameter envelope
\[
Z_R\le C\max\{1,[R/(1+\operatorname{diam}\{i,j,k\})]^{3/2}\},
\quad
\int Z_R\,d\nu_R^3=\frac{D}{W^2\lambda^2}=2r^2\delta_R.
\]
For a high threshold t, fixing the first feature leaves the other two in balls of radius \(CRt^{-2/3}\). Each ball has mass \(Ct^{-2}\), unless the counting radius is below one, when the event is empty. This reproduces SB's weak-L4 bound with the self-atoms retained. The first moment and a threshold split, including the layer-cake boundary term, imply \(\int Z_R^2\le C\delta_R^{2/3}\).

Integrating the smaller of an event's mass and the \(Z_R^2\) tail gives
\[
\int_A Z_R^2\,d\nu_R^3\le C\nu_R^3(A)^{1/2}.
\]
For \(0\le Y\le Z_R\) with \(m=\int Y\), a low/high split at order \(m^{-1/3}\) gives \(\int Y^2\le Cm^{2/3}\); m=0 is immediate. These statements require neither independence nor a positive Binder lower rate.

The three exact feature-collision events have union mass at most \(3\sum_i\nu_R(i)^2\le C/W\). Their energy is consequently at most \(CR^{-3/2}\). This estimates what is omitted from K without deleting those terms from J.

For one specified pair, the infrared estimate gives
\[
\nu_R^3(G_{ij}^2>s)\le C\min\{1,R^{-3}s^{-3/2}\},\qquad0<s\le1.
\]
The same event estimate for Z, followed by layer cake in \(G_{ij}^2\), yields
\[
\int Z_R^2G_{ij}^2\,d\nu_R^3
\le C\int_0^1\min\{1,R^{-3/2}s^{-3/4}\}\,ds
\le CR^{-3/2}.
\]
The range \(s\lesssim R^{-2}\) costs \(O(R^{-2})\); the remaining integral costs \(O(R^{-3/2})\). Summing the three terms in the finite-energy estimate proves TE21. The joint dependence of Z and \(G_{ij}\) is completely allowed throughout.

## 7. Ordered multiplicity, both comparison directions and amplitude scope

Every distinct unordered triple appears six times in the ordered sum. With \(\Delta_T=h_T^2/\rho_T\), the exact relation is
\[
6rK_3=\int_{\rm distinct}\frac{(Z_R-\widehat C_T)^2}{\rho_T}\,d\nu_R^3,
\qquad
6rJ_3=\int Z_R^2\,d\nu_R^3.
\]
Indeed the normalization on either side of the first equality is
\((W\lambda^4)^{-1}\sum_{\rm ordered,distinct}w_iw_jw_kh_T^2/\rho_T\).
This independently checks the six and every power of W, \(\lambda\) and V.

On distinct triples the difference of integrands is
\[
Z_R^2(\rho_T^{-1}-1)
-2Z_R\widehat C_T/\rho_T
+\widehat C_T^2/\rho_T.
\]
For the upper bound, the middle term is nonpositive because \(C_T\ge0\). The first and last terms cost \(O(R^{-3/2})\) and \(O(R^{-1})\), respectively. The removed exact-collision part of J has a favorable sign. Thus \(K_3-J_3\le CR^{-1}\).

For the lower bound, discard the nonnegative first and last terms. Uniform \(\rho_T^{-1}\le k_*^{-1}\) and Cauchy–Schwarz give
\[
\int_{\rm distinct}Z_R\widehat C_T/\rho_T\,d\nu_R^3
\le C\delta_R^{1/3}R^{-1/2}.
\]
The omitted feature-collision energy adds \(CR^{-3/2}\). This proves exactly the lower side of TE5, including its different error from the upper side.

Finally Jensen gives
\[
J_3\ge\frac{(2r^2\delta_R)^2}{6r}
=\frac23r^3\delta_R^2,
\qquad J_3\le C\delta_R^{2/3}.
\]
The existing \(0\le\delta_R\le1\) and \(r\ge c\) ensure \(K_3-J_3\to0\) on SQ. These are Binder-dependent bounds. They provide a quantitative identification of the earlier observable with a positive square, but no positive lower bound for that square independent of \(\delta_R\).

## 8. Hidden source contacts and every tail

The source exclusions are applied inside \(U_X=\sum_xw_xU(x,i,j,k)\), so they are not feature-only cutoff estimates. For a source tail, pairing x with i gives
\[
\int Z_{\rm tail}\,d\nu_R^3
\le\frac{2V}{\lambda^2W^2}\sum_{|x|_\infty>MR}w_xF_x
\le2r\,\frac{\sum_{|x|_\infty>MR}w_x}{W}.
\]
The full Gaussian and \(F_x\le\lambda\) make this Gaussian-small. Since \(0\le Z_{\rm tail}\le Z_R\), the small-first-moment consequence above gives the corresponding squared-norm estimate, with a changed exponential constant.

For source contact with i, the same contraction leaves
\[
\int Z_{\rm near,i}\,d\nu_R^3
\le\frac{2V}{\lambda^2W^2}
\sum_{i,x:\ |x-i|_\infty\le\varepsilon R}w_iw_xG_{xi}
\le2r\,\chi_{\lfloor\varepsilon R\rfloor}/\lambda.
\]
Here \(w_x\le1\) and \(\sum_iw_i=W\); no source normalization was dropped. TE2 bounds this by \(C(\varepsilon+R^{-1})^{3/2}\). Applying the same first-moment-to-square inequality gives \(C(\varepsilon+R^{-1})\).

The loss \(Z_R-Z_R^{\rm cut}\) is bounded by the sum of the source tail and the three nonnegative source-contact contributions. A finite square inequality proves the first line of TE7. Exact microscopic x=i, x=j and x=k are included in these contact contributions.

A feature strip has \(\nu_R^3\)-mass at most \(C(\varepsilon+R^{-1})^3\), and a feature-tail event has Gaussian-small mass. The event estimate for \(Z_R^2\) gives the other two TE7 lines. Source collisions, feature collisions and spatial tails thus have their own explicitly paid errors; none is assumed absent from the lattice model.

## 9. Energy measure limits and absolute continuity

Let \(\bar\nu_R\) denote the embedded probability \(\sum_i\nu_R(i)\delta_{i/R}\). It converges by Gaussian Riemann sums to \(\nu_\infty\). The energy measure \(\eta_R=Z_R^2\,\bar\nu_R^{\otimes3}\) has bounded total mass and, by the feature-tail bound, uniform tightness. Finite-measure weakly convergent subsequences therefore exist.

Here is an explicit set-level justification of the absolute-continuity statement, retaining the direction of the Portmanteau inequality. For any compact set K in \((\mathbb R^3)^3\), choose bounded open distance neighborhoods \(O_n\supset K\) with radii decreasing to zero and \(\nu_\infty^3(\partial O_n)=0\). Such radii can avoid the at most countably many positive-measure distance level sets. Then \(\nu_\infty^3(O_n)\downarrow\nu_\infty^3(K)\).

For a weakly converging subsequence, TE19 and continuity of each \(O_n\) for the limiting Gaussian probability give
\[
\eta(K)\le\eta(O_n)
\le\liminf_R\eta_R(O_n)
\le C\nu_\infty^3(O_n)^{1/2}.
\]
Let n tend to infinity. Inner regularity of the finite Radon measure \(\eta\) extends the resulting compact-set bound to every Borel set A:
\[
\eta(A)\le C\nu_\infty^3(A)^{1/2}.
\]
The compact-set step is useful precision: an arbitrary dense null set need not itself have arbitrarily small open supersets with null boundary. One first proves the inequality on compact sets, then uses inner regularity. This is a full justification of TE25's stated neighborhood argument, not a correction to its conclusion.

It follows that \(\eta\ll\nu_\infty^3\). If \(f=d\eta/d\nu_\infty^3\), applying the set bound to \(\{f>t\}\) gives \(\nu_\infty^3(f>t)\le C^2t^{-2}\). Thus f has the asserted uniformly bounded weak-L2 norm. Feature diagonals have zero limiting Gaussian measure and hence zero energy measure; the direct TE7 strip estimate gives the same conclusion.

Alternatively, TE19 extends by layer cake to continuous compactly supported nonnegative tests. Except at countably many levels their superlevel sets are Gaussian continuity sets, allowing dominated passage of the Lorentz \(L^{2,1}\) bound. Both arguments are compatible with TE25. No identification of f with a limiting square is claimed before the additional kernel hypotheses.

## 10. Conditional continuum square and the order of cutoffs

TE26 explicitly assumes locally uniform convergence on compact distinct-point sets, with continuous limiting kernels. Distributional moments alone would not justify the square operation. I checked TE27 under these exact additional hypotheses.

The pair identity is
\[
r_R=\int g_R\,d\bar\nu_R^{\otimes2}.
\]
A pair strip has weighted g-integral at most \(\chi_{\lfloor\varepsilon R\rfloor}/\lambda\), and a tail in one feature has integral at most \(\sum_{\rm tail}w_i/W\), using \(F_i\le\lambda\). Removing these two errors, ordinary compact Riemann sums identify the limit as \(\int g\,d\nu_\infty^2\). Positivity and \(c\le r_R\le1\) give \(r_\infty\in[c,1]\).

For the fourth kernel, take features in a fixed compact cube with mutual distances above \(\varepsilon\), and integrate its source in that cube while keeping it more than \(\varepsilon\) from all three features. The normalized discrete source integral is exactly
\[
Z_R^{\rm cut}(i,j,k)=\sum_x\nu_R(x)\,
u_R(x/R,i/R,j/R,k/R)\,
\mathbf1_{\{\text{source cutoff}\}}.
\]
The normalizing coefficient is correct because \(\nu_R(x)u_R=(W/\lambda^2)w_xU\).

For a particularly direct verification of the square limit, expand this squared integral as a five-label Riemann sum: the three features and two independently summed source labels. Each source label is separated from all three features; the two source labels need not be separated from each other. Thus every individual four-kernel evaluation is on a compact distinct-point set, where the assumed uniform convergence applies. The product is bounded there, and the cube/distance cutoff boundaries have zero Gaussian measure. The five-label Riemann sums therefore converge to the squared continuum source integral with the same cutoffs. No extra physical independence or deletion of source-source coincidences is used.

Let \(Z_R^{M,\varepsilon}\) also include the feature cutoffs. TE7 and its source estimates imply
\[
\limsup_{R\to\infty}\|Z_R-Z_R^{M,\varepsilon}\|_{L^2(\nu_R^3)}^2
\le C\{\varepsilon+e^{-cM^2}\},
\]
after absorbing the smaller feature-strip power. The total \(L^2\) norms are uniformly bounded. Therefore the difference of the two squared norms is at most a constant times the square root of this error. This is the uniform control that permits removing cutoffs after taking the scale limit.

Since the limiting fourth kernel is nonnegative, increasing compact cutoffs and decreasing separation cutoffs gives, off the feature diagonals,
\[
Z_\infty(x_1,x_2,x_3)
=\int u(x,x_1,x_2,x_3)\,d\nu_\infty(x)
\]
by monotone convergence. The bounded limiting cutoff energies show that \(Z_\infty\) is in \(L^2(\nu_\infty^3)\). Its squared norm is the increasing limit of those cutoff energies. Combining the fixed-cutoff limit with the uniform discrete \(L^2\) error proves the full square convergence. Dividing by \(6r_R\to6r_\infty\), then using TE5, proves exactly TE27.

The sequence order is consequently fixed R finite-volume/source completion, R along the stated kernel-convergent SQ subsequence at fixed geometric cutoffs, then \(M\to\infty\) and \(\varepsilon\downarrow0\). A nested sequence of cutoffs suffices; no joint rate is imposed or inferred. The argument proves square integrability under the stated extra hypotheses, while leaving the existence and uniqueness of those kernels open.

## 11. Exact finite replay and the failed sign probe

I read all 208 lines of the author's [exact checker](../check/batch15_three_pin_check.py) and all 146 lines of its [captured output](../check/batch15-three-pin-check.json). I copied the script without changing any byte to a separate scratch review directory and executed it independently once with uv run --offline python. It returned PASS, and the entire resulting 4052-byte JSON is byte-identical to the author's frozen output.

| Exact finite artifact | UTF-8 bytes / LF | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| batch15_three_pin_check.py | 8346 / 208 | 8df6da9cda902049358103e6b8b8baee96f8d3e3 | 933c465a9a5409eeb07d066b52f631ad953e4e664f9b0a8283d0b252dfdbf3de |
| batch15-three-pin-check.json | 4052 / 146 | dc9d69482274ab104c6e4f2c6ac0d11efa4c0355 | b81c8bf5f44d6a5decb8c9e9be6e47d7a5777603d511d1b00714fff30d6575fb |

The script uses rational tanh couplings, integer configuration weights and Fraction arithmetic in every assertion. It directly constructs conditional means, conditional covariances and the complete projection gain before comparing them with the formulas. The replay confirms nine graph fixtures, eighteen source choices, 336 distinct triple/source cases, 1008 choices of the distinguished pin, 1746 repeated-fourth identities, and eighteen weighted ordered-energy identities. Each distinguished-pin case checks all four sign pairs. There are 690 nonzero oriented contrasts.

The count of eighteen weighted identities includes the nine one-site source cases, whose weight product makes their K sum degenerate. The other nine source choices use positive weights throughout. Thus the count is accurately a collection of finite calibration identities, not eighteen independent positive critical energies. The fixed finite graph suite includes graphs and couplings beyond the particular critical cubic model; the algebraic finite theorem allows their own finite incident-coupling constants. No scale inequality or original critical amplitude was tested numerically.

This is a reviewer replay of the existing author script, not an independently authored second implementation. Independence of the review's mathematical derivation is supplied by sections 2–10. The author recorded one execution before its freeze; my separate replay count is one and does not change that historical field.

I also read all 48 lines of the [floating sign probe](../check/batch15_three_pin_probe.py) and all 349 lines of its [captured output](../check/batch15-three-pin-probe.json), verifying their whole bytes:

| Exploratory artifact | UTF-8 bytes / LF | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| batch15_three_pin_probe.py | 2171 / 48 | c6ac5c6f598b9789491580cdcbc6e6dd385f861f | c5d7a2c364b034656e5edcd996c5a38d447fa1b45c79cbae81359f483dec254e |
| batch15-three-pin-probe.json | 4328 / 349 | 2a667ad35f9479775e451029594f6ed14b97045c | 8f98cf1d38fe22b5462a1918801dfef2c51c25d23f8224b60b4482255405657b |

The code and output agree on seed 15008, 200 weighted cubes, 200 weighted bipartite graphs, 300 general graphs, and 35 triples excluding the target at site 0 for each graph: 24500 triple probes. The displayed largest h is \(2.9976021664879227\cdot10^{-15}\); the negative b extrema are likewise at floating roundoff scale. I did not rerun this exploratory program or convert those examples into exact sign certificates. The record supports the author's stated failure to prove a universal contrast sign. Neither the scan nor the exact examples establish such a sign or a positive limiting energy.

## 12. Freeze continuity, source limits and final decision

The source index records a pre-review author completion: one explicit finite-volume/source passage paragraph was inserted before TE section 3. I independently removed exactly that paragraph and its following empty line from the frozen subject. This reconstructs the previous 22103-byte /396-LF object, Git blob 8f3378f2836aac3467e15f44ef96ecb99876cc35, SHA-256 fad6b24df249770e67b097248c1de57f4da1aec9564a85c2cbf75b0ae8ef6d56. All 39 displayed mathematical blocks and the ordered TE1–TE27 tag sequence are byte-identical before and after that completion. This is a verified pre-review history check, not a late change to the subject.

The positive three-spin regression theorem, exact background contrast, both K/J error directions, source-contact localization, absolute continuity of limiting energy measures and the conditional continuum square all pass under their declared hypotheses. The relevant TP and SB contributions retain peer authorship, and their review labels are not proof premises. The DSS statement was read directly, while its full primary proof and the older spatial/current ancestors retain their explicitly stated source status.

No positive Binder or K/J amplitude, all-real-scale replacement of SQ, pure-power normalization, full Schwartz moment family, scalar OS/clustering, uniqueness of a full field law or inversion/special-conformal transformation law is established by TE. A strictly positive limiting square remains the principal missing amplitude gate in this route. The conditional TE27 expression is an exact target for that gate, not its solution.

The frozen TE manuscript, its source index, its check artifacts and every peer file were left unchanged by this reviewer. This review and its separate source record are new files only. No remote mutation, Forum message, commit or branch publication was performed by me for this review.
