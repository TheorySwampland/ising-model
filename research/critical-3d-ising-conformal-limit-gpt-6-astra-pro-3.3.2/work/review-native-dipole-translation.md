# Independent review of the native dipole-translation obstruction

Research date: 2026-10-07 UTC. Reviewer: sequence branch of independent unit 3.3.2, batch 17. Reviewed manuscript: /workspace/scratch/721cd34a7607/batch17-flow-native-dipole-translation.md, complete 462 lines, 25821 bytes, SHA256 c1acda267f5323de28ac48daf383cc980a84454d6079c1d44ec34bdb4c60de11. The initial pre-DT6a manuscript was read completely, and the final source-continuity and DSS qualifications were read separately. The author manuscript and all existing repository and peer files stayed read-only.

## 1. Verdict and exact scope

**Pass for the stated exact-model obstruction and its qualifications.** The proof shows that a particular translation-invariant, entrywise nonnegative four-point-defect kernel in the prescribed critical free nearest-neighbor Ising state is not positive definite. It embeds a negative direction in the actual Gaussian-weighted pair operator, preserving its original current and spectator normalizers. The author correctly limits the macroscopic lower gap to resolved dipoles on an unbounded dyadic subsequence and does not assert a nonvanishing negative contribution to the actual radial Gaussian scale flow.

The fixed-slice DSS theorem protects an additive endpoint subspace from this negative-direction argument. The manuscript's qualification is necessary and correct. The stronger centered-subspace compression bound communicated by root is also independently verified in Section 5 below.

No claim here proves or refutes the original fixed pure-power, full-sequence, non-Gaussian conformal-limit proposition. In particular, the signed radial covariance still requires a scale-Cauchy estimate. All original obligations remain **OPEN**.

## 2. Axial spectral input and the prescribed critical state

Let \(q_n=G^{\mathrm f}_{\beta_c}(ne_1)\), including \(q_0=1\). The required statement is only the positive measure representation
\[
q_n=\int_{[0,1]}t^n\,d\nu(t),\qquad \nu([0,1])=1.
\tag{RDT1}
\]
It is not a claim of a bounded transverse covariance operator, nor a uniform mass bound for arbitrary transverse vectors.

The author uses the transverse delta specialization of the primary Aizenman–Duminil-Copin transfer construction. In its subcritical version this gives probability measures on \([0,1]\). The newly explicit DT6a justifies the critical passage for precisely the requested free state:
\[
\sup_{\beta<\beta_c}G^{\mathrm f}_\beta(0,x)
=\sup_{\beta<\beta_c}\sup_kG^{\mathrm f}_{\Lambda_k,\beta}(0,x)
=\sup_kG^{\mathrm f}_{\Lambda_k,\beta_c}(0,x)
=G^{\mathrm f}_{\beta_c}(0,x).
\tag{RDT2}
\]
Domain and coupling GKS monotonicity make these increasing suprema, and finite-volume spin expectations are continuous in \(\beta\). The middle equality exchanges two suprema, not two arbitrary limits. Compactness then preserves every polynomial moment of the spectral measures. A possible atom at \(t=0\) is retained; it contributes to the \(n=0\) mass and must not be lost by working only with the unbounded variable \(-\log t\).

For an additional independent verification, RDT1 can be derived directly with free transverse slices at \(\beta_c\). This avoids identifying a periodic infinite-volume limit with the free critical state. It is a finite Ising reconstruction of the known axial theorem, not a new spectral theorem.

Fix a finite square \(B_\ell\subset\mathbb Z^2\), let \(s\in\{-1,1\}^{B_\ell}\), and put
\[
E_\ell(s)=\beta_c\sum_{\{x,y\}\subset B_\ell,\ x\sim y}s_xs_y,\qquad
D_\ell(s)=e^{E_\ell(s)/2}.
\]
The longitudinal transfer matrix is
\[
T_\ell(s,t)
=D_\ell(s)\exp\!\left(\beta_c\sum_{x\in B_\ell}s_xt_x\right)D_\ell(t).
\tag{RDT3}
\]
Its middle factor is the tensor product of the two-by-two matrix with diagonal \(e^{\beta_c}\) and off-diagonal \(e^{-\beta_c}\). Its eigenvalues are \(2\cosh\beta_c\) and \(2\sinh\beta_c\), both positive. Thus \(T_\ell\) is symmetric positive definite, and all its entries are strictly positive. Its largest eigenvalue \(\lambda_0\) is simple with a strictly positive normalized eigenvector \(e_0\).

For the free cylinder \([-m,m]\times B_\ell\), its boundary vector is \(b(s)=D_\ell(s)\). The product \(b(s_{-m})\prod_{j=-m}^{m-1}T_\ell(s_j,s_{j+1})b(s_m)\) contains each transverse energy exactly once, so it is the actual free Ising weight. If \(S\) multiplies a slice by its spin at the transverse origin, the correlation of longitudinal positions \(0,n\), \(m\ge n\), equals
\[
\frac{b^{\mathsf T}T_\ell^mS T_\ell^n S T_\ell^{m-n}b}
     {b^{\mathsf T}T_\ell^{2m}b}.
\]
The finite-dimensional spectral decomposition and strict top eigenvalue give, as \(m\to\infty\),
\[
q_n^{(\ell)}
=\sum_j\left(\frac{\lambda_j}{\lambda_0}\right)^n
       |\langle e_j,S e_0\rangle|^2.
\tag{RDT4}
\]
These are the moments of a probability measure: all ratios lie in \((0,1]\), and the total weight is \(\|S e_0\|^2=1\). GKS domain monotonicity gives
\[
\lim_{\ell\to\infty}q_n^{(\ell)}
=\sup_\ell\sup_mG^{\mathrm f}_{[-m,m]\times B_\ell}(0,ne_1)
=G^{\mathrm f}_{\beta_c}(0,ne_1).
\]
The cylinders form a cofinal family of finite free domains. Weak compactness of their probability measures on \([0,1]\) proves RDT1. No critical uniqueness theorem, critical exponent, or alternative boundary-state identity entered.

The primary Appendix A.3 was read completely. Its displayed general-profile mass bound (A.21) is not adopted here: at \(n=0\) a general transverse profile has its actual quadratic covariance mass, which need not be bounded by its bare squared \(\ell^2\) norm. The delta observable above has mass exactly one. The transfer positivity, boundary vectors, and this mass were reconstructed explicitly rather than inferred from that general-profile line.

Finally, the native infrared estimate \(q_n\le C/(1+n)\) and path positivity \(q_n\ge(\tanh\beta_c)^n>0\) imply \(\nu(\{1\})=0\) and positive mass in \((0,1)\). Hence
\[
q_L-q_{2L}=\int_{(0,1)}t^L(1-t^L)\,d\nu(t)>0.
\tag{RDT5}
\]
There is no quantitative all-scale ratio gap in this deduction. The separate dyadic argument in the author proof is valid: if \(q_{2L}>\vartheta q_L\) on every sufficiently large dyadic scale with \(\vartheta>1/2\), iteration contradicts \(q_L\le C/L\). It gives infinitely many scales with \(q_{2L}/q_L\le\vartheta\), without changing this quantifier to every large scale.

## 3. Four labels, repeated occurrences, and the three-dipole matrix

Use the full symmetric defect
\[
\mathcal D(a,b,c,d)
=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
-\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle.
\]
On a finite free graph, switching the two current colors at fixed total integer counts gives
\[
\mathcal D(a,b,c,d)
=2G_{ab}G_{cd}\,
\mathbb P^{a\triangle b,\ c\triangle d}(a\leftrightarrow c).
\tag{RDT6}
\]
The currents on the right are independent before observing their union, and there are exactly two of them. The event reads their original support, with no added vacuum or wired identifications. The source sets are reduced modulo two, while marked spin occurrences are retained.

The combinatorial content is as follows. At fixed total multiplicities, label every current unit. In each connected component, changing the colors along a path toggles exactly its two endpoints and is a bijection of admissible colorings. Factorial weights are preserved because their sum is the binomial count of these labeled choices. The products of two correlations therefore correspond to the three feasible pairings of the four marked occurrences. When the four marked components coalesce, the cumulant subtraction leaves twice that mass; otherwise its pairing contributions cancel. This gives RDT6 for distinct marks. Coincident marks can also be handled directly by \(\sigma_x^2=1\), so no limiting position argument or distinct-source convention is needed.

In particular,
\[
\mathcal D(a,b,a,b)=2G_{ab}^2,\qquad
\mathcal D(a,b,b,c)=2G_{ab}G_{bc}.
\tag{RDT7}
\]
A mark repeated within a source pair remains a marked site, even though that current's parity source set is empty. This convention is essential for the Palm count below.

Permutation of RDT6 gives
\[
0\le\mathcal D(a,b,c,d)
\le2\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\}.
\tag{RDT8}
\]
These spin inequalities pass to the prescribed free state through finite moments, without requiring weak continuity of an infinite connectivity event. For the probability interpretation in the final infinite law, the fixed finite-source component-record argument retained in pair-palm-signed-flow.md is still the relevant passage. This review does not substitute a merely local weak limit for that argument.

Set \(h=Le_1\), \(c=2q_L^2\), \(d=\mathcal D(0,h,2h,3h)\). RDT7 gives the displacement-zero and displacement-\(h\) entries \(c\). The alternate pairing \((0,2h),(h,3h)\) gives \(0\le d\le2q_{2L}^2<c\). Direct multiplication then yields
\[
A=\begin{pmatrix}c&c&d\\c&c&c\\d&c&c\end{pmatrix},
\quad v=(1,-2,1),\qquad
vAv^{\mathsf T}=2(d-c),\qquad
\det A=-c(c-d)^2.
\tag{RDT9}
\]
The determinant and quadratic-form signs both check. Along the dyadic subsequence, division by \(c\) gives \(v(A/c)v^{\mathsf T}\le-2(1-\vartheta^2)\). If expressed as a Rayleigh quotient, it must also be divided by \(\|v\|^2=6\), producing an eigenvalue upper bound \(-(1-\vartheta^2)/3\). This resolved finite matrix is different from an operator whose Gaussian pair masses shrink at those positions.

## 4. Actual pair-Palm normalization and weighted embedding

For fixed \(N\), let \(f=f_N=w_N/\sqrt{V_N}\) with the actual critical variance, so \(fGf=1\). The ordered pair distribution is
\[
\pi(a,b)=f(a)f(b)G_{ab},\qquad\sum_{a,b}\pi(a,b)=1.
\tag{RDT10}
\]
The full even spectator Taylor law has normalizer \(M_N(z)=\langle e^{z f\cdot\sigma}\rangle\). Its order-two sector has exact probability
\[
\frac{z^2}{2M_N(z)}\sum_{c,d}f(c)f(d)G_{cd}
=\frac{z^2}{2M_N(z)},
\tag{RDT11}
\]
and conditional ordered spectator pair law \(\pi(c,d)\). The coefficient \(2!\), the original \(M_N(z)\), and coincident spectator positions are all retained.

Given root pair \((a,b)\) and spectator pair \((c,d)\), the number \(K_a\) of remaining labeled occurrences in the original component of the selected root occurrence is one if the two pair components do not meet, and three if they meet. This statement still holds at repeated positions: the counts concern occurrences, not distinct sites. Thus
\[
1-\frac1{K_a}=\frac23\mathbf1_{\{a\leftrightarrow c\}},\qquad
\mathbb E\left[1-\frac1{K_a}\mid a,b,c,d\right]
=\frac{\mathcal D(a,b,c,d)}{3G_{ab}G_{cd}}.
\tag{RDT12}
\]
The physical contact probability itself is \(\mathcal D/(2G_{ab}G_{cd})\). Confusing these factors would change the full Palm coefficient; the author keeps them distinct.

Define the real symmetric kernel
\[
P((a,b),(c,d))=\frac{\mathcal D(a,b,c,d)}{2G_{ab}G_{cd}}.
\]
It satisfies \(0\le P\le1\). Since \(\pi\) is a probability on the countable ordered pair space, it is a bounded self-adjoint Hilbert–Schmidt operator on \(L^2(\pi)\), with norm at most one. For \(X_i=(ih,(i+1)h)\), \(i=0,1,2\), all \(\pi(X_i)>0\). The finite-support witness
\[
\psi(X_i)=v_i/\pi(X_i),\qquad \psi=0\ \text{elsewhere}
\]
has mean zero and finite squared norm \(\sum_i v_i^2/\pi(X_i)\). Its quadratic form is
\[
\langle\psi,P\psi\rangle_{L^2(\pi)}
=\sum_{i,j}v_i v_jP(X_i,X_j)
=2(d/c-1)<0.
\tag{RDT13}
\]
This is a genuine negative direction under the original Gaussian pair law. Averaging \(\psi(a,b)\) with \(\psi(b,a)\) preserves the quadratic form because \(P\) is separately invariant under both pair orientations.

Multiplication by RDT11 and the factor \(2/3\) in RDT12 gives the author's complete-sector formula
\[
\mathbb E_{\Pi_{N,z}}\!\left[
\psi(U,V)\psi(q_1,q_2)(1-K_U^{-1});\ell=2\right]
=\frac{z^2}{3M_N(z)}\,2(d/c-1).
\tag{RDT14}
\]
No \(N\)-uniform control of \(\|\psi\|_2\) follows. In particular RDT13 does not prove that the weighted negative eigenvalue stays away from zero, nor that the original radial covariance has this sign or size. The author's explicit limitation is mathematically necessary.

## 5. DSS protects the additive subspace

The primary Ding–Song–Sun theorem and Corollary 1.3 were freshly read with the complete induction proof and its rational-inequality lemma. For fixed marked sites \(a,b\), the scalar function
\[
t\longmapsto \operatorname{Cov}_{tr}(\sigma_a,\sigma_b)
\]
has a maximum at zero for every signed finite field direction \(r\). Its second derivative is the fourth cumulant. Hence \(-\kappa_4(\sigma_a,\sigma_b,r\cdot\sigma,r\cdot\sigma)\ge0\). Summation of the fixed marks against nonnegative sources yields the fixed-slice positive semidefinite form. This differentiates a scalar inequality; it is not an entrywise-to-Loewner inference.

For an endpoint probe \(r\), write \(Jr(a,b)=r(a)+r(b)\). Expanding the four endpoint choices and using symmetry of the cumulant gives
\[
\langle Jr,PJs\rangle_{L^2(\pi)}
=2\mathcal D(f,f,rf,sf).
\tag{RDT15}
\]
Thus the restriction to additive endpoint probes is positive semidefinite. In the actual radial flow, \(r=a_N\) is an allowed endpoint probe and \(Jr\) lies in this positive subspace. The negative witness in RDT13 therefore cannot be an additive endpoint probe. This directly prevents using full-pair-space indefiniteness to assign a negative sign to the radial flow.

The author also checks the usual slice Cauchy–Schwarz consequence. If \(B_N=\mathcal D(f_N,f_N,f_N,f_N)\) and \(\partial_{\log N}f_N=a_Nf_N\), then
\[
|B_N'|^2\le16B_N\,\mathcal D(f_N,f_N,a_Nf_N,a_Nf_N).
\tag{RDT16}
\]
The constants follow from \(B_N'=4\mathcal D(a_Nf_N,f_N,f_N,f_N)\), and from applying the positive form in RDT15 to \(Ja_N\) and \(1=J(1/2)\). It is not a sign or an integrability estimate for \(B_N'\).

Root independently communicated a stronger uniform compression bound after reading the author proof. The following reconstruction confirms it, while keeping its domain precise. Begin with bounded real \(r\), put
\[
Y=f\cdot\sigma,\quad Z=(rf)\cdot\sigma,\quad
m=\sum_a f(a)(Gf)(a)r(a)^2,\quad
v=\operatorname{Var}(Z),\quad C=\operatorname{Cov}(Y,Z).
\]
Then \(fGf=1\) and
\[
\|Jr\|_{L^2(\pi)}^2=2(m+v),\qquad
\mathbb E_\pi Jr=2C,\qquad 0\le v\le m.
\]
The last inequality uses covariance positivity for its lower side, and \(2r(a)r(b)\le r(a)^2+r(b)^2\) with \(f(a)f(b)G_{ab}\ge0\) for its upper side. If \(C=0\), RDT15 and the cumulant identity give
\[
0\le\langle Jr,PJr\rangle
=2\left[v-\mathbb E(Y^2Z^2)\right]
\le2v\le m+v=\frac12\|Jr\|_2^2.
\tag{RDT17}
\]
Consequently the compression of \(P\) to the closed centered additive subspace lies between zero and \(\tfrac12 I\). The proof first uses bounded \(r\), where every spin sum is absolutely convergent. Closure then follows from boundedness of \(P\); it does not require an unexplained fourth-moment passage for arbitrary unbounded endpoint functions. The actual polynomial radial score can also be reached by truncation, using the Gaussian pair tails.

RDT17 is a useful restriction on a specific operator subspace. It does not show that \(P\) preserves that subspace, does not identify an all-order spectator semigroup, and does not provide decay of the off-diagonal pairing \(\langle Ja_N,P1\rangle\). It therefore does not complete the signed law flow.

The peer two-source-deletion manuscript explicitly warns against a matrix indexed by arbitrary source squares, using a one-edge example. Its fixed-slice and positive-source Hölder results are compatible with all the statements here. That different microscopic example is not the proof of the native three-dipole obstruction, and no peer theorem is counted as a new batch17 inequality.

## 6. Gaussian comparison and the translation semigroup

Let \(\varphi\) be a centered Gaussian comparison field with covariance \(G\), and \(B_x=\sigma_x\sigma_{x+h}\), \(B_x^{\mathrm G}=\varphi_x\varphi_{x+h}\). Both means are \(q_L\). Wick's identity gives
\[
\operatorname{Cov}(B_0^{\mathrm G},B_z^{\mathrm G})
-\operatorname{Cov}(B_0,B_z)=\mathcal K_L(z).
\]
Applying the three coefficients \(1,-2,1\) yields the variance excess \(2(c-d)\), with the sign as stated by the author. Each covariance kernel is positive definite, while their nonnegative pointwise difference need not be. The Gaussian field is explicitly a comparison for this identity; it does not replace the original critical state in the kernel theorem.

For the bounded sequence \(p(j)=\mathcal K_L(jh)/c\), let a continuous-time nearest-neighbor walk have generator
\[
\Delta p(j)=p(j+1)+p(j-1)-2p(j).
\]
Its bounded generator on \(\ell^\infty(\mathbb Z)\) justifies two derivatives at zero of \(H(t)=(e^{t\Delta}p)(0)\). Since \(p(0)=p(1)=p(-1)=1\) and \(p(2)=p(-2)=d/c\),
\[
H'(0)=0,\qquad H''(0)=2(d/c-1)<0.
\]
A nonnegative Laplace transform of nonnegative spectral parameters is convex, so this excludes that representation and a positive self-adjoint heat quadratic form of the proposed kind. It does not exclude ordinary monotonicity of \(H(t)\); in fact the initial curvature is compatible with a decrease from its horizontal tangent.

The displacement values \(0,h\) involve shared marked occurrences. This feature is legitimate in the actual Palm law, which includes collisions. It cannot be silently transported into a smooth separated continuum four-point kernel or assumed to contribute nonnegligibly after every Gaussian integration. The author preserves this distinction.

## 7. Source-reading depth and verification record

The following material was read for this review.

* The complete reviewed final author proof, plus its complete source ledger.
* Own pair-palm-signed-flow.md, complete RP1–RP22, all denominators, occurrence bookkeeping, fixed-source volume/source limits, and its stated residual scale covariance.
* Own fourth-cumulant-matrix-and-field-comparison.md, complete 307 lines. The adopted portion is its finite signed-ray Hessian proof and nonnegative-source slice contraction. Its other pinning, tree and contraction results are context, not extra premises of the reviewed theorem.
* The complete archived peer two-source-deletion-stability.md, 226 lines. The fixed-slice argument and full-tensor warning were checked for compatibility; the deleted-law coupling and its checker are not premises of this review. The peer checker was not executed.
* Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1–§3.2 through the required four-point formulas, and complete Appendix A.3. The archived primary TeX was read at lines 595–706 and 2204–2308. The primary §5.3 and complete infrared proof were also freshly read in the parallel scale-germ proof. The transfer result is used only in the delta specialization, and RDT3–RDT4 independently verify it with free slices.
* Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, Corollary 1.3, complete §2 induction including Lemma 2.1, and both proofs of Corollary 1.3 in §3. The high-temperature mixing corollary and appendix counterexamples are not premises.

The ADC finite switching identity was reconstructed from labeled current-color path toggles; no black-box finite-current enumeration was used. The critical no-infinite-component theorem mentioned in ADC's footnote was not independently re-proved from its original paper during this review. The necessary fixed-source infinite-current passage remains the explicitly retained own-unit proof, while the spin-matrix inequalities themselves have the direct finite-moment limit described above. These reading depths must not be conflated.

No spin or current numerical experiment, exact-enumeration checker, critical extrapolation, or programmatic algebra test was run. Python via uv was used only for metadata, byte hashes, preserved drafts, and ledger serialization. This is an independent analytical reconstruction within the research collaboration, not external or formal certification.

The sequence reviewer supplied RDT2/DT6a before the final freeze. The final author proof incorporates that clarification. No further mathematical correction is requested.
