# A matrix posterior budget, whitened Fisher information and growing-strength output convergence

Adopted in Ising 3.3.3, batch 50, after the [complete independent review](review-whitened-fisher-and-growing-strength.md). The exact finite Fisher bound holds at all finite precision; the complete-density limit has the stated Binder-dependent growing window. The frozen mathematical body is unchanged. [Sources and participation](../input/strength-extension-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. New coordinating-root author manuscript; not adopted until a complete nonauthor review. The root authored the earlier FA/BD density arguments. The normalized DSS and EG Gaussian-filter mechanism, FO fractional diagrams, and peer 3.3.5 OP's explicit degree accounting are credited separately below. No independent-root-review status is claimed for this manuscript.

The finite matrix calculation removes the extra factor \(1+\|A\|\) from the previously available whitened Fisher bound. With the already proved FA finite-moment lemma and a precisely quantified unfurled version of OP's diagrams, it gives full original Gaussian-output TV convergence on a slowly growing strength interval. The Binder-vanishing premise remains on the same SQ list. Neither that premise nor the original conformal-limit theorem is proved.

## WF1. Finite original experiment and entrywise posterior covariance

Let \(\mu\) be a finite zero-field ferromagnetic pair Ising law with finite nonnegative couplings, and let \(I\) be a finite observation set. Write \(G_{ij}=E_\mu\sigma_i\sigma_j\). For deterministic \(s_i\ge0\), put
\[
 S=\operatorname{diag}(s_i),\quad
 u=\sqrt S\,\sigma_I,\quad Y=u+Z,\quad
 A=Euu^{\mathsf T}=\sqrt S\,G_I\sqrt S,\quad C=I+A,
 \tag{WF1}
\]
where \(Z\) is an independent standard Gaussian vector. Zero-precision coordinates can be omitted. Set
\[
 R_{ij}=E\!\left[E(\sigma_i\mid Y)E(\sigma_j\mid Y)\right],
 \qquad P=E\!\left[E(u\mid Y)E(u\mid Y)^{\mathsf T}\right].
\]
Then
\[
 \boxed{\quad 0\le R_{ij}\le\sum_{k\in I}s_kG_{ik}G_{jk},
 \qquad 0\le P_{ij}\le(A^2)_{ij}.\quad}
 \tag{WF2}
\]
Both inequalities are entrywise. They are not claims \(R\preceq GSG\) or \(P\preceq A^2\) in Loewner order.

To prove WF2, reveal the Gaussian coordinates in any fixed order. Given all previous coordinates, the posterior is the same pair model with real single-site fields. For the next site \(k\), put
\[
 a_{ik}=\frac{E(\sigma_i\mid{\rm past},\sigma_k=+1)
                   -E(\sigma_i\mid{\rm past},\sigma_k=-1)}2 .
\]
Monotonicity and normalized DSS give \(0\le a_{ik}\le G_{ik}\), with the original zero-field graph as reference. For \(i=k\), this is \(a_{kk}=G_{kk}=1\). The conditional mean of every \(\sigma_i\), as the new site channel is read, is affine in the new conditional mean of \(\sigma_k\). If \(m=E(\sigma_k\mid{\rm past})\), its cross energy increment is therefore
\[
 E\!\left[(m_i^{\rm new}-m_i^{\rm old})
          (m_j^{\rm new}-m_j^{\rm old})\mid{\rm past}\right]
 =a_{ik}a_{jk}M(s_k,m).
 \tag{WF3}
\]
Here \(M(s,m)\) is the binary Gaussian-channel prediction gain. The scalar innovation equation \(dm_t=(1-m_t^2)dW_t\) gives
\[
 0\le M(s,m)=\int_0^s E(1-m_t^2)^2\,dt
 \le s(1-m^2)\le s .
 \tag{WF4}
\]
The middle inequality follows also from \(E(1-m_t^2)=1-m^2-M(t,m)\) and \((1-m_t^2)^2\le1-m_t^2\).

Cross increments at different revealing steps are orthogonal by conditional-expectation martingales. Their initial means are zero. Sum WF3 and use WF4 to prove the first part of WF2; multiply by \(\sqrt{s_is_j}\) for the second part. No smallness of \(s_i\), \(\sum_i s_i\), dimension or \(\|A\|\) enters. Signed pre-existing fields can be used within this step, but the displayed zero-start matrix theorem uses the original zero-field prior. An informative initial observation would add its initial covariance matrix.

The primary DSS setup and Theorem 1.1/(1.3), including the signed common infinite-field convention, were directly reopened at https://arxiv.org/html/2107.09243v3, lines 48--77. The use is the single-site nonnegative infinite perturbation, not a conjectured monotonicity along an arbitrary field ray.

## WF2. Exact Fisher identity and the improved bound

Let \(p\) be the law of \(Y\), \(Q=N(0,C)\), and let
\[
 \nu(z)=\frac{dp}{dQ}(C^{1/2}z),\qquad z\sim\gamma=N(0,I).
\]
The finite mixture density is smooth and strictly positive. Its matched score in original coordinates is
\[
 r(Y)=\nabla_y\log\frac{dp}{dQ}(Y)
     =E(u\mid Y)-AC^{-1}Y.
 \tag{WF5}
\]
Indeed the output score relative to Lebesgue measure is \(E(u\mid Y)-Y\), while the Gaussian reference score is \(-C^{-1}Y\).

Since \(E[E(u\mid Y)Y^{\mathsf T}]=E[uY^{\mathsf T}]=A\) and \(EYY^{\mathsf T}=C\),
\[
 E[rr^{\mathsf T}]=P-A^2C^{-1}\succeq0.
\]
Whitening gives the exact identity
\[
 I_\gamma(\nu):=E_\gamma\frac{|\nabla\nu|^2}{\nu}
 =E_p[r^{\mathsf T}Cr]
 =\operatorname{Tr}(CP)-\operatorname{Tr}A^2 .
 \tag{WF6}
\]
Every entry of \(C\) is nonnegative. Applying only the entrywise comparison WF2 inside this trace,
\[
 \boxed{\quad I_\gamma(\nu)
 \le\operatorname{Tr}(CA^2)-\operatorname{Tr}A^2
 =\operatorname{Tr}A^3.\quad}
 \tag{WF7}
\]
All objects are finite matrices here. This argument avoids a false matrix-order comparison. It improves the previously available \((1+\|A\|)\operatorname{Tr}A^3\) upper bound; it does not assert equality.

The standard Gaussian logarithmic Sobolev inequality, applied to \(\sqrt\nu\), consequently gives the finite one-sided entropy budget
\[
 D(p\Vert Q)\le\tfrac12 I_\gamma(\nu)
 \le\tfrac12\operatorname{Tr}A^3 .
 \tag{WF8}
\]
It gives no reverse entropy or inverse-density estimate. In particular a bound growing with strength is not a vanishing entropy statement.

## WF3. Original critical source and degree constants

Use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Keep its original full Gaussian source
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 F_i=\sum_xw_xG(i-x),\quad\lambda=F_0,\quad
 V=\sum_{x,y}w_xw_yG(x-y),
\]
\[
 \delta_R=-\frac{\kappa_4(X_w)}{2V^2},\qquad
 s_i=\alpha w_i/\lambda,\quad \alpha>0 .
 \tag{WF9}
\]
On the already constructed SQ list, after one fixed initial cutoff,
\[
 V\asymp W\lambda,\quad V\le W\lambda,\quad
 0\le F_i\le\lambda,\quad
 G(i-j)\le C\frac{\lambda}{W}k_R(i,j),\quad
 k_R=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}.
 \tag{WF10}
\]
The Gaussian masses \(\mu_i=w_i/W\) satisfy the uniform ball bound
\(\mu(B_\infty(x,t))\le C(t/R)^3\) for \(t\ge1\).
Weighted Schur gives \(\|A_I\|\le\alpha\) for every finite observation restriction. The triangle diagram, already used in MG/FA, gives
\[
 \operatorname{Tr}A_I^3\le C\alpha^3 .
 \tag{WF11}
\]
For completeness its kernel product is \(k_{12}k_{23}k_{31}\). A two-point cluster has singular exponent \(3/2<3\); the complete three-point cluster has \(9/2<6\). The discrete dyadic spanning-tree sum is uniformly finite, including all coincident sites and the terminal long-distance bin. Thus WF7 is uniform in \(I\) and \(R\) with upper bound \(C\alpha^3\), for every \(\alpha>0\).

We use the following explicit all-order cumulant estimate:
\[
 \boxed{\quad
 \|\kappa_{2r}(\sqrt S\,\sigma_I)\|_{\rm HS}^2
 \le e^{C r^2\log(r+1)}\alpha^{2r}\delta_R^{1/(r+1)},
 \qquad r\ge2 .
 \quad}
 \tag{WF12}
\]
The constant \(C\) is independent of \(r,\alpha,R,I\). Here and below tensors are ordered symmetric tensors with all repeated physical labels retained.

The source of the quantitative constant is peer 3.3.5 OP4--OP14, fully read with its complete review at b73bc3004c8e0a60993e2b051d47f9f0af5c899e. Its explicit counting strengthens the earlier unspecified fixed-degree constants in our FO. We reconstruct the unfurled application needed here, rather than treat a folded estimate as an unfurled one.

Put
\[
 U_r(\mathbf i)=(W/\lambda)^r|\kappa_{2r}(\mathbf i)|,
 \qquad p_r=2+1/r.
\]
The absolute common-positive-source estimate OP4 is
\[
 \sum_{\mathbf i}\prod_jw_{i_j}|\kappa_{2r}(\mathbf i)|
 \le (2r)!\,16^{r-1}V^{r-2}[-\kappa_4(X_w)].
\]
It follows, using \(V\le W\lambda\), that
\[
 \int U_r\,d\mu^{2r}
 \le2(2r)!\,16^{r-1}\delta_R .
 \tag{WF13}
\]
This is an absolute mixed-tensor bound derived from a single positive-source Lee--Yang moment deficit and the proper even-partition recursion. No alternating sign of higher mixed cumulants is assumed.

For the higher norm, FO's forbidden-pair cancellation gives a nonnegative matching-family majorant for \(U_r^2\). A family consists of one matching plus an avoiding matching for each of its \(r\) edges; it has at most \(r+1\) members and no common edge. Its fractional graph has degree two at each vertex and pair weight at most \(2-2/(r+1)\). A pair of disjoint matchings is not required. There are at most
\[
 (r+1)((2r-1)!!)^{r+1}\le e^{C r^2\log(r+1)}
\]
such families; the finite cumulant partition coefficient is at most \((2r)^{3r}\).

After raising the graph monomial to \(p_r/2=1+1/(2r)\), every nontrivial cluster has three-dimensional integrability margin at least \(1/(r+1)\). For a pair use its enlarged exponent \(2-1/(r+1)\). For \(a\ge3\) vertices use total internal weight at most \(a(1+1/(2r))\), giving margin
\(3(a-1)-3a(1+1/(2r))/2\); its smallest allowed case \(r=2,a=3\) is \(3/8\).
A rooted ranked spanning tree has at most \(n^{n-2}(n-1)!\) choices, \(n=2r\). Its at most \(n-1\) dyadic sums each cost \(C(r+1)\). All rounding costs are exponential in \(r\), since total enlarged edge weight is \(O(r)\). Integrate the remaining root against the probability \(\mu\). Thus the same OP counting, now with no source vertex folded out, proves
\[
 \int U_r^{p_r}\,d\mu^{2r}
 \le e^{C r^2\log(r+1)} .
 \tag{WF14}
\]
The innermost physical bin has length one. This includes collisions instead of deleting continuum diagonals.

Interpolation between powers one and \(p_r\) yields
\[
 \int U_r^2\,d\mu^{2r}
 \le e^{C r^2\log(r+1)}\delta_R^{1/(r+1)}.
\]
Multiplying by \((\alpha/\lambda)^{2r}\) and undoing the \(W/\lambda\) normalization gives WF12. This reconstruction uses the matching majorant and degree accounting, not OP's unrelated sparse-mask cardinality theorem or native deletion bound.

## WF4. Finite matched moments without a density \(L^2\) assumption

For a finite \(I\), put \(Z^\circ=C_I^{-1/2}Y_I\), and write
\(D_n=E[H_n(Z^\circ)]\), with \(H_n\) the ordered standard Gaussian Hermite tensor. Its covariance is exactly the identity, so \(D_1=D_2=0\); all odd \(D_n\) vanish by spin flip.

For \(n=2\ell\ge4\), the matched Hermite tensor is the sum over labelled set partitions into even blocks of size at least four of products of the corresponding higher cumulant tensors. This follows by expanding
\[
 E e^{t\cdot Z^\circ-|t|^2/2}
 =\exp\left\{\sum_{r\ge2}\frac{\kappa_{2r}(Z^\circ)[t^{\otimes2r}]}{(2r)!}\right\}
\]
to this one finite degree. The identity only requires finite moments at that degree.

Higher cumulants come from the original spin signal. Since
\(\|C_I^{-1/2}\|_{\rm op}\le1\), WF12 bounds each whitened block as well. The Hilbert--Schmidt norm of a tensor product is the product of norms; symmetrization is a contraction. If block sizes are \(2r_1,\ldots,2r_k\), then \(\sum r_j=\ell\) and
\[
 \prod_j e^{C r_j^2\log(r_j+1)}\le e^{C\ell^2\log(\ell+1)},\qquad
 \sum_j\frac1{r_j+1}\ge\frac1{\ell+1}.
\]
The number of set partitions is at most \((2\ell)^{2\ell}\). Triangle inequality, its square, and these bounds give
\[
 \frac{\|D_{2\ell}\|_{\rm HS}^2}{(2\ell)!}
 \le e^{C\ell^2\log(\ell+1)}
       \alpha^{2\ell}\delta_R^{1/(\ell+1)} .
 \tag{WF15}
\]
All constants fit the same degree order. For \(m\ge2\), define
\[
 \Delta_{2m}^2=\sum_{n=1}^{2m}\frac{\|D_n\|_{\rm HS}^2}{n!}.
\]
Summing WF15, and using \(\alpha^{2\ell}\le(1+\alpha)^{2m}\), gives
\[
 \Delta_{2m}^2\le
 e^{C m^2\log(m+1)}(1+\alpha)^{2m}
 \delta_R^{1/(m+1)} .
 \tag{WF16}
\]

The already proved FA Gaussian Fisher/finite-moment lemma states
\[
 \|\nu\gamma-\gamma\|_{\rm TV}
 \le \sqrt{\frac{I_\gamma(\nu)}{4(m+1)}}
       +\frac12\,3^{m/2}\sqrt{\Delta_{2m}} .
 \tag{WF17}
\]
Its total variation convention is \(\sup_E|p(E)-q(E)|\). The proof truncates
\(\sqrt\nu\) in Gaussian Sobolev space, uses finite polynomial pairing and finite-polynomial hypercontractivity. It does not assume \(\nu\in L^2(\gamma)\), nor multiply unbounded Hermite polynomials by an unproved density series. We retain that complete proof and its nonauthor review.

Combining WF11, WF16 and WF17 yields one constant \(C\), independent of \(m,\alpha,R,I\), such that
\[
 \boxed{\quad
 \|p_{\alpha,R,I}-Q_{\alpha,R,I}\|_{\rm TV}
 \le C\frac{\alpha^{3/2}}{\sqrt{m+1}}
 +\exp\!\left\{
 C m^2\log(m+1)+\frac m2\log(1+\alpha)
 -\frac{\log\delta_R^{-1}}{4(m+1)}
 \right\}.
 \quad}
 \tag{WF18}
\]
The harmless finite factors \(1/2\) and \(3^{m/2}\) were enlarged into \(C\). A bound exceeding one remains a valid upper bound.

## WF5. Actual countable records and a growing strength window

For every fixed \(R,\alpha\), the original countable output and the Gaussian process with covariance \(I+A\) exist on their original coordinate space. Every finite coordinate subset satisfies WF18 with the same right side. Total variation on a countably generated product sigma-field is the supremum of its increasing-cylinder variations, as follows by conditional approximation under \((p+Q)/2\). Hence WF18 holds for the complete records.

The finite graphical proof is passed first through the true free outer limit at fixed observation/source cutoffs. Finite spin distributions, moments and Gaussian mixture densities converge. Remove the positive deterministic source cutoff at fixed \(R\) using its \(\ell^1\) tail and the same full \(V,\lambda\); the FO/OP nonnegative majorants justify the absolute cumulant sums. Only then exhaust observation windows. This is the established FO/BD/FA source order. No limiting infinite random-field Gibbs measure is required. Finite \(m,\alpha\) are held fixed during these operations, but their resulting constants in WF18 are uniform, so scale-dependent finite choices are now legitimate.

The one-sided entropy bound also passes: for fixed \(R,\alpha\), WF8--WF11 uniformly bound the entropies of the finite-marginal density martingale under the consistent Gaussian reference. Entropy uniform integrability gives a density of the original full output, and the entropy is at most \(C\alpha^3/2\). This optional observation proves \(p\ll Q\); no reverse absolute continuity or inverse moment at large strength is inferred.

Suppose \(\delta_R\to0\) along a subsequence of this same SQ list, and put \(L_R=\log\delta_R^{-1}\). If deterministic integers \(m_R\to\infty\) and upper strengths \(M_R\ge1\) satisfy
\[
 M_R^3=o(m_R),\qquad
 m_R^3\log(m_R+1)=o(L_R),
 \tag{WF19}
\]
then
\[
 \boxed{\quad
 \sup_{0<\alpha\le M_R}
 \|p_{\alpha,R}-Q_{\alpha,R}\|_{\rm TV}\longrightarrow0 .
 \quad}
 \tag{WF20}
\]
Indeed \(M_R\le m_R\) eventually, so the positive exponent in WF18 is
\(o(L_R/(m_R+1))\); that quotient tends to infinity. The first term is uniformly \(o(1)\).

A simple explicit family is
\[
 M_R=L_R^\eta,\qquad m_R=\lfloor L_R^b\rfloor,\qquad
 0<\eta<1/9,\quad 3\eta<b<1/3 .
 \tag{WF21}
\]
For example \(M_R=L_R^{1/12}\), \(m_R=\lfloor L_R^{3/10}\rfloor\) gives, after a model-dependent tail threshold,
\[
 \sup_{0<\alpha\le L_R^{1/12}}\|p_{\alpha,R}-Q_{\alpha,R}\|_{\rm TV}
 \le C L_R^{-1/40}+\exp\{-cL_R^{7/10}\}.
 \tag{WF22}
\]
The constants depend on the fixed SQ class, not on the observation dimension. The rate is in the actual defect, whose convergence has not been proved. No prescribed numerical schedule in \(R\) is obtained by replacing \(L_R\) with \(\log R\) without an appropriate defect upper bound.

## WF6. Attribution, checks and remaining target

The new finite result is WF2--WF8 and its use in the quantitative complete-output window. The conditional binary half-jump, scalar Gaussian innovation and original-law passages are the credited DSS/EG mechanisms. FA supplied the Fisher/moment lemma; FO supplied the forbidden-pair fractional diagram. Peer 3.3.5 OP supplied the explicit \(\exp(Cr^2\log(r+1))\) degree accounting and the factorial absolute common-source bound; WF13--WF16 explicitly reconstruct their unfurled matched-density use. Peer PT was also read with its complete review: it proves a different pure-noise-reference cubic posterior theorem on a dense vanishing-strength schedule, including a useful covariance-only erasure/Gaussian linear ordering. It is contextual rather than a premise here.

The finite matrix proof uses exact conditional expectations, and the degree proof is analytical. No new numerical checker or proof by finite enumeration is needed or claimed. The fixed source ledger records actual full reading and remote identities separately.

WF20 does not give density convergence at arbitrary diverging strength, posterior convergence after an informative hard native background, or a plane-normalized theorem. It gives no new positive Binder lower bound, native recovery upper bound, fixed-power all-real-mesh field law, all-moment uniqueness or Möbius covariance. Those original obligations remain open.

