# Complete nonauthor review of the whitened Fisher and growing-strength argument

Adopted in Ising 3.3.3, batch 50. Root read this entire 276-LF review and its 220-LF source ledger, following the complete 286-LF author read. The reviewer did not participate in WF authorship; its separate UE support contribution is disclosed. [Frozen originals](../input/strength-extensions/frozen-manuscripts.json) and [coordinating reconstruction](review-strength-extensions.md).

2026-10-08 UTC. Reviewer: the current Ising 3.3.3 retained-profile investigator. This is a review of the frozen coordinating-root WF author, not an author revision. The original author and every peer source were left unchanged.

**Verdict: accepted within the stated scope; no mandatory mathematical or source-scope repair.** WF2--WF8 hold for every finite zero-field ferromagnetic pair Ising model and every finite nonnegative diagonal precision. The quantitative cumulant and moment estimates WF12--WF18 hold on the existing SQ radii with one degree-independent initial radius cutoff and the displayed explicit degree costs. Consequently WF20--WF22 give total variation convergence of the complete original bulk Gaussian output to its covariance-matched Gaussian law on the stated slowly growing strength windows, conditional on Binder defect tending to zero along these same SQ radii.

This verdict does not establish that conditional premise, the plane-normalized CP17 experiment, informative native-background recovery, arbitrary growing-strength output convergence, or the original non-Gaussian conformal full limit.

## RW1. Exact object, independence and reading scope

The reviewed object is root-unbounded-strength/whitened-fisher-and-growing-strength.md, all 286 LF / 16,759 bytes, SHA256 7462d42160c89cbd16e4b0961e5525934f75b3da3f3da31534e7c07801aec385, Git blob 66676bf20f3a2e2750100c72afb903b1b02cb43b. Its author source ledger is 137 LF / 8,302 bytes, SHA256 805faaa8ae9cccb49d009371ce3f85c1149d54b07733c043a1a63a8da2934f70, blob 467f804bb9e6499a77fa78bb4301b8b883e65449. Both were fully read and their saved identities were independently recomputed. The supplied wf-frozen-v1.json agrees.

The reviewer previously authored the separate bounded-profile retained-record manuscript RP in this task and used already available FA, SA and other inputs there. The reviewer also proposed a target-support extension of the high-strength posterior-energy route to root; that is a contribution, not an independent review of UE. RP and UE are neither WF premises nor independently certified here. The reviewer did not participate in the authoring of the frozen WF matrix proof, degree reconstruction or growth calculation. The present mathematical reconstruction began after receipt of that frozen manuscript. No forthcoming all-strength posterior-energy theorem is used here.

The following reading boundaries are exact.

| Object | Complete reading and use in this review |
|---|---|
| WF author and author ledger | All 286 and 137 LF; every equation WF1--WF22 and the attribution/limit sections |
| FA original author | All 236 LF, read in the current task; the Gaussian Fisher/finite-moment lemma is independently reconstructed below |
| FA original nonauthor review | All 158 LF, including the square-root-density proof, finite pairing, countable passage and its participation disclosures |
| Peer 3.3.5 OP author and review | All 458 and 195 LF; OP4--OP14 are the quantitative inputs, while the sparse-mask and native sections were also read but are not WF premises |
| FO published author and review | All 370 and 101 LF; forbidden-pair cancellation, fractional families, the rooted MST proof, source induction and original-law limits |
| MG published author | All 358 LF; the earlier finite score/Fisher calculation and its actual same-SQ triangle bound |
| SQ published author | All 245 LF; the same quasirecord list and endpoint envelope, without a new independent audit of all its primary ancestors |
| CH Section 4 extraction | All 40 LF; only its unconditional Gaussian log-Sobolev/hypercontractive proof |
| Original DSS paper | Fresh setup, Theorem 1.1/(1.3) and Corollary 1.3, HTML lines 48--77; not a fresh reading of the full induction |
| Fröhlich--Rodriguez Lee--Yang source | Fresh Theorem 1/(2.1)--(2.4), PDF page 3, lines 129--168; not a new audit of the full paper |

The exact OP author and review were also freshly fetched through the read-only GitHub plugin at immutable commit b73bc3004c8e0a60993e2b051d47f9f0af5c899e. Their entire UTF-8 bodies equal the local source copies, and the returned blobs are respectively 3f5b82316720a6fbe8fb1e981a5f4f626e80a871 and 7cd5874849e1751687ee01f4e74084ccb5f8ae61. This is a fresh independent source check, not an inference from another unit's acceptance label.

The published own-unit checkpoint c7f82e98998e746694a57f32825fd048e83ed7c9, tree dc057ff76254e0f3e0b454ec2eed9b6f58191320, and its 04:43:48 UTC verification are root-reported provenance. This reviewer independently rehashed the relevant local files but does not claim a fresh complete remote-tree verification. The exact original and published FA identities remain distinct. Peer PT was contextual in the WF author's reading; this reviewer did not freshly read PT or certify it as a premise.

## RW2. Finite cross-prediction increments and entrywise covariance

Keep the finite model, zero-field prior, original couplings and deterministic precision matrix \(S\) in WF1. Previously observed Gaussian coordinates contribute real single-site fields. They do not alter pair couplings. At the next observed site \(k\), the primary [DSS Theorem 1.1](https://arxiv.org/html/2107.09243v3) applies with a nonnegative infinite perturbation only at \(k\), against the possibly signed finite background already present. The zero-field reference difference divided by two equals \(G_{ik}\). Thus the conditional half-jump satisfies \(0\le a_{ik}\le G_{ik}\); for \(i=k\) it is exactly one. No monotonicity along a general field ray is inferred.

Write \(m_k\) for the current conditional mean of the binary spin at \(k\). Conditional expectation of another spin is affine in that binary spin, so, when the new scalar channel is read,
\[
 m_i^{\rm new}-m_i^{\rm old}
 =a_{ik}(m_k^{\rm new}-m_k^{\rm old}).
 \tag{RW1}
\]
Here \(a_{ik}\) is fixed given the past. Consequently the conditional cross increment is \(a_{ik}a_{jk}M(s_k,m_k)\), exactly WF3.

For the scalar channel represented as \(dX_t=\sigma\,dt+dB_t\), its binary posterior satisfies \(dm_t=(1-m_t^2)dW_t\). Hence
\[
 M(s,m)=E(m_s-m)^2=\int_0^sE(1-m_t^2)^2\,dt.
\]
The integrand is nonnegative and at most \(E(1-m_t^2)=1-m^2-M(t,m)\le1-m^2\). This verifies all inequalities in WF4, including the sufficient bound \(M(s,m)\le s\). No uniform small-precision expansion is used.

For different reveal steps the martingale increments have zero cross expectation. Their initial values vanish by the original zero-field spin-flip symmetry. Summing RW1's cross energies and using the deterministic half-jump bound gives
\[
 0\le R_{ij}\le\sum_ks_kG_{ik}G_{jk}.
 \tag{RW2}
\]
Multiplication by \(\sqrt{s_is_j}\) gives \(0\le P_{ij}\le(A^2)_{ij}\). Each assertion is entrywise. A Loewner upper bound on \(P\) by \(A^2\) has not been proved or used. In particular, a nontrivial informative initial record would contribute its initial prediction covariance; it cannot be silently set to zero.

Zero precisions cause no issue. Conditional spin laws have full support at finite fields, and hidden vertices remain in the original finite graph. The entire calculation is valid at arbitrary finite strength and dimension.

## RW3. The whitened trace identity and the exact cancellation

For the original observation \(Y=u+Z\), differentiation of its finite Gaussian-mixture density gives
\[
 \nabla\log(p/Q)(Y)=E(u\mid Y)-AC^{-1}Y=:r.
\]
Since \(E[E(u\mid Y)Y^{\mathsf T}]=A\) and \(EYY^{\mathsf T}=C\), direct expansion yields
\[
 E[rr^{\mathsf T}]=P-AC^{-1}A
                 =P-A^2C^{-1}\succeq0.
 \tag{RW3}
\]
The positive-semidefinite assertion here concerns an actual residual covariance. It is different from the unproved matrix ordering excluded in RW2.

Under \(y=C^{1/2}z\), the relative gradient becomes \(C^{1/2}r\). Therefore
\[
 I_\gamma(\nu)
 =\operatorname{Tr}\{C(P-A^2C^{-1})\}
 =\operatorname{Tr}(CP)-\operatorname{Tr}A^2.
 \tag{RW4}
\]
Every entry of \(C=I+A\) is nonnegative by ferromagnetic zero-field correlations. Thus the entrywise inequality RW2 can be summed against \(C_{ji}\) in this trace:
\[
 I_\gamma(\nu)
 \le\operatorname{Tr}(CA^2)-\operatorname{Tr}A^2
 =\operatorname{Tr}A^3.
 \tag{RW5}
\]
This establishes the new improvement without multiplying an earlier unwhitened bound by \(\|C\|\). It is the reason the growth calculation uses \(\alpha^3\), rather than an additional factor \(1+\alpha\).

Gaussian log-Sobolev, applied by truncation to \(\sqrt\nu\), gives \(D(p\Vert Q)\le I_\gamma(\nu)/2\). The finite mixture has the smoothness and finite Fisher energy needed for that extension. This proves WF8. It supplies one-sided entropy only; no reverse entropy, inverse likelihood moment, or large-strength mutual absolute continuity follows from it.

## RW4. Same-SQ spatial normalization and the triangle budget

The argument uses precisely the Gaussian \(w\), \(W\), \(\lambda\), \(V\), prescribed infinite critical free state and SQ list already used in FO/MG. The selected radii are \(R=\lfloor n/16\rfloor\), with a fixed quasirecord constant. A single initial radius cutoff suffices for their kernel envelope and ball estimate. There is no intersection with a separate favorable sequence.

The exact positive Gaussian convolution bound \(F_i\le\lambda\) gives both \(V\le W\lambda\) and \(\|A_I\|\le\alpha\) by weighted Schur, uniformly over every finite \(I\). The lower comparison \(V\asymp W\lambda\) and \(\lambda\gtrsim R^{3/2}\) are the same source bounds; their constants do not depend on degree.

MG24's triangle estimate can be checked directly. On a configuration of three vertices, let \(r\) be one plus the shortest pair distance and \(D\) one plus the longest. At most six choices identify a shortest pair and a spatial root. When \(1\le r\le D\lesssim R\), the product kernel is bounded by
\(C(R/r)^{3/2}(R/D)^3\), while the conditional Gaussian mass is bounded by \(C(r/R)^3(D/R)^3\). The dyadic sum is therefore dominated by
\[
 C\sum_{h\ge0}(h+1)2^{-3h/2}<\infty.
 \tag{RW6}
\]
If \(D\gtrsim R\), the two larger-distance factors are bounded and the remaining single kernel is integrable by the same ball estimate. The physical bin \(r=1\) includes exact collisions and uses \(\mu_i\le C/R^3\). This covers the full infinite Gaussian tail.

Consequently \(\operatorname{Tr}A_I^3\le C\alpha^3\), with one constant for all \(I,R,\alpha\). This is the triangle budget, not a claimed improvement of the distinct endpoint square diagram.

For later interpolation, the actual defect satisfies \(0<\delta_R\le1\). The nonnegative weights \(-\kappa_4(i,j,k,l)\) give nonnegativity; their positive repeated onsite contribution makes the full positive-source defect strict. The upper bound follows from \(EX_w^4\ge V^2\). Thus \(L_R=\log\delta_R^{-1}\) is well-defined, and increasing a positive power of \(\delta_R\) decreases the quantity.

## RW5. Explicit common-source cumulant constants

I independently checked the positive-source argument behind OP4 rather than replacing its coefficient by an unspecified degree constant. For a finite nonnegative source \(Y=\sum a_i\sigma_i\), the finite multivariate [Lee--Yang theorem](https://arxiv.org/pdf/1205.6643), Theorem 1, applies to \(h_i=za_i\). Zero coefficients follow by approximation and Hurwitz. The spin-flip-symmetric moment generating function is \(F(z^2)\), where \(F\) is entire of order at most one half. Its genus-zero product has the form \(\prod_j(1+b_jz^2)\), \(b_j>0\), without a nonconstant exponential factor.

For \(v=EY^2\), \(d=-\kappa_4(Y)\), coefficient comparison gives \(\sum b_j=v/2\), \(\sum b_j^2=d/12\). The probability that \(r\) independent draws from the normalized \(b_j\)'s collide is at most \(\binom r2\sum(b_j/\sum b)^2\). Comparing the all-distinct coefficient with the Gaussian moment gives exactly
\[
 0\le(2r-1)!!v^r-EY^{2r}
 \le \binom{2r}{4}(2r-5)!!\,v^{r-2}d.
 \tag{RW7}
\]
This is the Gaussian moment deficit for one positive source, not an alternating-sign theorem for every higher mixed cumulant.

Before source summation, ordinary pointwise Wick domination and the moment-cumulant identity imply that \(|\kappa_{2r}|\) is bounded by the Wick deficit plus the products of absolute cumulants over all proper even partitions with a non-pair block. Summing the same positive coefficients on all labels factorizes these products. If there are \(k\) non-pair blocks, the factor \(v^{r-2k}d^k\) is at most \(2^{k-1}v^{r-2}d\), using \(d\le2v^2\). All physical repetitions remain present.

Let \(t_2=1\) and use the resulting safe recursive coefficients. The labelled-partition exponential formula gives
\[
 U(x)=\sum_{r\ge2}\frac{t_r}{(2r)!}x^r
 =\frac{x^2e^{x/2}}{24}
  +\frac12\{e^{x/2+2U(x)}-e^{x/2}-2U(x)\}.
 \tag{RW8}
\]
The removed all-pair and full-block contributions are exactly the two subtractions. The apparent full-order coefficient on the right cancels, so this is a triangular recursion.

On \(|x|,|u|\le1/16\), the map's derivative in \(u\) has modulus at most \(e^{5/32}-1<1/4\), and its value at zero has modulus at most \(e^{1/32}/6144<1/4096\). It maps the closed \(u\)-disk strictly inside itself and is a uniform contraction. Its holomorphic fixed point agrees with the formal series, is bounded by \(1/16\), and Cauchy's bound gives \(t_r\le(2r)!16^{r-1}\). Thus OP4, including its precise constant, follows.

For \(U_r=(W/\lambda)^r|\kappa_{2r}|\), this proves
\[
 \int U_r\,d\mu^{2r}
 =\frac{T_r(w)}{(W\lambda)^r}
 \le2(2r)!16^{r-1}\delta_R.
 \tag{RW9}
\]
The zero-variance case is trivial. Fixed-support free-volume convergence and then deterministic positive-source tails justify the corresponding statement in the actual infinite state; higher mixed-cumulant monotonicity is unnecessary.

## RW6. Unfurled fractional diagrams and uniform degree accounting

FO4--FO11 were checked with their full review. The finite switching recursion permits formal repeated labels by auxiliary leaves with increasing couplings. For a fixed forbidden formal pair \(e\), the pure-pair terms in the cumulant partition formula cancel: for a partition of the remaining labels into \(q\) blocks the coefficients are \((-1)^q q!\) and \(q\) copies of \((-1)^{q-1}(q-1)!\). Every surviving Wick matching avoids \(e\).

If \(N_r=(2r-1)!!\) and \(c_r=\sum_{\pi\ {\rm even}}(|\pi|-1)!\), this gives the usual finite pair-avoiding matching bound. Crude counts give \(N_r\le(2r)^r\) and \(c_r\le(2r)^{3r}\). The threshold argument selects one matching and, for each of its \(r\) edges, a matching avoiding that edge. Removing duplicates leaves between two and \(r+1\) members with no common edge. It does not require two disjoint matchings.

For each such family, assign pair weight twice its membership fraction. Every vertex has weighted degree two, each pair has weight at most \(2-2/(r+1)\), and total edge weight is \(2r\). The number of families is at most \((r+1)N_r^{r+1}\le e^{Cr^2\log(r+1)}\). The square of the cumulant is bounded by \((c_rN_r)^2\) times the sum of these nonnegative graph monomials.

After multiplication of graph exponents by \(p_r/2=1+1/(2r)\), write the enlarged exponents as \(a_{ij}\). Every cluster \(B\) with \(|B|\ge2\) has margin
\[
 3(|B|-1)-\frac32\sum_{\{i,j\}\subset B}a_{ij}
 \ge\frac1{r+1}.
 \tag{RW10}
\]
For a pair, its enlarged weight is at most \(2-1/(r+1)\), giving the stronger margin \(3/[2(r+1)]\). For \(a\ge3\) vertices the total internal weight is at most \(a(1+1/(2r))\). The resulting margin is increasing in \(a\), and its worst permitted case \(r=2,a=3\) equals \(3/8\ge1/3\). These numerical margins were recomputed rather than inferred from fixed-degree finiteness.

For completeness, the rooted discrete MST calculation works as follows. Choose a minimum spanning tree for lengths \(1+|x_i-x_j|_\infty\), with a deterministic ranking of its edges. The MST exchange property bounds each pair kernel by the kernel of the highest-ranked edge on its tree path. Assign that pair exponent to this edge. Bin short edges dyadically and put all lengths at least \(R\) into one unconstrained terminal bin. Integrating a child conditional on its parent costs \(C(t/R)^3\), uniformly in the fixed root position.

For the first \(j\) ranked tree edges, the accumulated exponent is exactly the sum of internal exponents of the components of their forest. Hence the prefix scale exponent is the sum of their strict cluster margins. At least one component is nontrivial for \(j\ge1\), so every prefix margin is at least \(1/(r+1)\). Changing from ordered dyadic depths to their successive differences bounds the sum by a product of at most \(2r-1\) factors
\[
 (1-2^{-1/(r+1)})^{-1}\le C(r+1).
 \tag{RW11}
\]
There are at most \(n^{n-2}(n-1)!\), \(n=2r\), rooted tree/ranking choices. All ball and rounding costs are \(C^{O(r)}\), since the total enlarged exponent is \(2r+1\). Thus each graph has rooted integral at most \(e^{Cr\log(r+1)}\). The innermost physical bin has length one, so none of the collision terms is discarded. Terminal long edges cost mass at most one, so the full Gaussian tail is included.

This is the unfurled calculation with all \(2r\) vertices, and its remaining root is integrated against the probability \(\mu\). Raising a finite nonnegative family sum to \(p_r/2\) costs the family count to the power \(p_r/2-1\). All matching, partition, family, tree and normalization constants therefore give
\[
 \int U_r^{p_r}\,d\mu^{2r}\le e^{Cr^2\log(r+1)}
 \tag{RW12}
\]
with one \(C\) independent of \(r,R,\alpha,I\). This does not pretend that OP's folded estimate is already an unfurled tensor estimate; it reconstructs the latter from the actual majorant and quantified graph proof.

Interpolation of RW9 and RW12 gives a power \((p_r-2)/(p_r-1)=1/(r+1)\) on the first norm. Thus
\[
 \int U_r^2\,d\mu^{2r}\le
 e^{Cr^2\log(r+1)}\delta_R^{1/(r+1)}.
\]
The normalization is exact:
\[
 \|\kappa_{2r}(\sqrt S\,\sigma_I)\|_{\rm HS}^2
 =(\alpha/\lambda)^{2r}
   \sum_{\mathbf i\in I^{2r}}\prod_jw_{i_j}|\kappa_{2r}(\mathbf i)|^2
 \le\alpha^{2r}\int U_r^2\,d\mu^{2r}.
 \tag{RW13}
\]
This proves WF12 for the ordered tensor including repeated physical labels. No growing observation dimension has entered its constant.

## RW7. Matched Hermite moments and the finite Fisher lemma

For a finite observation set, covariance whitening has operator norm at most one because \(C=I+A\succeq I\). All cumulants of order at least three of the whitened output arise from the whitened spin signal. Its first two matched Hermite tensors vanish exactly, and all odd ones vanish by spin flip.

Expanding the finite-order cumulant generating identity gives \(D_{2\ell}\) as a sum over labelled partitions into even blocks of size at least four. For block half-sizes \(r_j\), one has \(\sum r_j=\ell\). Hilbert--Schmidt tensor products multiply their norms, and whitening/symmetrization are contractions. The product of squared cumulant bounds has cost at most \(e^{C\ell^2\log(\ell+1)}\alpha^{2\ell}\delta_R^{\sum_j1/(r_j+1)}\). Since \(\sum_j1/(r_j+1)\ge1/(\ell+1)\), it has the needed defect factor. At most \((2\ell)^{2\ell}\) partitions occur; their squared triangle-inequality cost fits the same exponential bound. Division by \((2\ell)!\) only improves it. This proves WF15 and, upon summing \(\ell\le m\), WF16.

Here is an independent reconstruction of the whole FA finite Gaussian lemma. Let \(g=\sqrt\nu\), let \(f\) be its orthogonal Hermite projection to total degrees at most \(m\), and set
\[
 e=\|g-f\|_2,\qquad a=\|f\|_2^2=\langle g,f\rangle=1-e^2.
\]
The Gaussian Sobolev spectral identity gives
\[
 e^2\le\frac{\|\nabla g\|_2^2}{m+1}
      =\frac{I_\gamma(\nu)}{4(m+1)}.
 \tag{RW14}
\]
The polynomial \(f^2\) has degree at most \(2m\). Exact finite Hermite pairing and Cauchy--Schwarz, followed by finite-polynomial hypercontractivity, give
\[
 \left|\int(\nu-1)f^2\,d\gamma\right|
 \le\Delta_{2m}\|f^2\|_2
 \le3^m a\,\Delta_{2m}.
 \tag{RW15}
\]
The last inequality is \(\|f\|_4\le3^{m/2}\|f\|_2\), obtained from the unconditional CH Section 4. All polynomial moments are finite in the actual finite Gaussian mixture. No infinite Hermite expansion of \(\nu\) is paired against an unbounded function.

It follows that \(\|gf-1\|_2^2\le e^2+3^m\Delta_{2m}\). Using
\(\nu-1=g(g-f)+(gf-1)\), \(\|g\|_2=1\), and Cauchy--Schwarz gives
\[
 \|p-\gamma\|_{\rm TV}
 \le e+\tfrac12\,3^{m/2}\sqrt{\Delta_{2m}}.
 \tag{RW16}
\]
Together with RW14 this is exactly WF17, with the author's convention \(\sup_E|p(E)-q(E)|\).

In particular \(\Delta_{2m}^2\) from WF16 enters RW16 through its fourth root. This yields the denominator \(4(m+1)\) in the negative defect exponent, the positive term \((m/2)\log(1+\alpha)\), and a polynomial-pairing factor \(3^{m/2}\). Absorbing only the latter and the already quantified constants into \(Cm^2\log(m+1)\) proves WF18. No \(L^2\) density bound, inverse-density estimate or unquantified constant depending on \(m\) is hidden.

## RW8. Original laws, complete records and order of limits

The finite graphical argument is first applied with fixed finite observation and positive-source supports. Take increasing free outer boxes to the prescribed critical free state. All finite spin marginals and their moments converge. For fixed observed coordinates the finite Gaussian-mixture densities and derivatives converge pointwise; the corresponding finite covariance matrices and their square roots converge as well. Thus Fatou passes the nonnegative Fisher integrands and the entropy bound if needed.

Finite-free correlations are entrywise bounded by those of the prescribed infinite state. The trace \(\operatorname{Tr}A^3\) is a sum of nonnegative triangle products, so the eventual infinite-state triangle bound dominates every finite outer box. The strict spatial SQ estimates themselves are used after this true infinite-state limit, rather than assumed for a volume depending on the growing degree.

At fixed \(R\), the source cutoffs tend uniformly as spin observables to \(X_w\), since \(\sum_xw_x<\infty\). Therefore their variances and every fixed cumulant converge. The absolute tensor sums over increasing source supports are monotone nonnegative sums. Applying the finite-source OP estimate and then this deterministic tail passage proves the full-source bound; no monotonicity of higher mixed cumulants or cancellation of a possibly unbounded signed sum is required. The observational calibration and final normalizers remain the original full \(\lambda,V\).

Now exhaust the countable original Gaussian observation coordinates. Their law \(p\) and the centered Gaussian law \(Q\) with finite covariance matrices \(C_I=I+A_I\) are consistent on the same coordinate product space. At each \(R,\alpha,m\), WF18 is independent of the observation set. For \(\mathcal F_n\) generated by an increasing exhaustion and \(M=(p+Q)/2\), conditional approximation of \(1_E\) by \(E_M(1_E\mid\mathcal F_n)\) in \(L^1(M)\) gives
\[
 \|p-Q\|_{\rm TV}
 =\sup_n\|p|_{\mathcal F_n}-Q|_{\mathcal F_n}\|_{\rm TV}.
 \tag{RW17}
\]
The integrands lie in \([0,1]\), so each approximate difference is bounded by the corresponding finite total variation, by layer-cake integration. This proves the complete-record version of WF18 without an initial absolute-continuity assumption.

For the optional density assertion, the finite likelihoods in original coordinates form a mean-one \(Q\)-martingale. At each fixed \(R,\alpha\), their entropy bound \(E_Q L_n\log L_n\le C\alpha^3/2\) gives uniform integrability because \(x\log x\) has bounded negative part and superlinear positive growth. Hence the limiting likelihood has mean one and represents exactly the original complete output. Relative entropy is the supremum of finite-marginal entropies. This proves \(p\ll Q\) and the same one-sided bound, but does not prove reverse absolute continuity.

Finite-dimensional whitenings need not be consistent; only their invariant finite TV and entropy estimates are passed to original coordinates. No white-noise sample is claimed to lie in \(\ell^2\), and no infinite Gibbs law with sampled random fields is introduced.

The free-volume, positive-source and observation exhaustions hold for every fixed finite \(m,\alpha,R\), and the base constants in the displayed degree budgets are uniform in \(m,\alpha,I\). It is therefore legitimate to insert a scale-dependent but finite \(m_R,\alpha_R\) afterward. A threshold \(R_0\) depending secretly on degree would prevent the claimed growth window; the actual diagram and source bounds above introduce none.

## RW9. Quantitative growth conditions and the displayed example

Suppose \(\delta_R\to0\) along a subsequence of this same SQ list, and write \(L=L_R\). For \(0<\alpha\le M\), the first term of WF18 is at most \(C\sqrt{M^3/(m+1)}\). Under \(M^3=o(m)\) it tends to zero, and \(M\le m\) eventually.

The positive exponent in the second term is bounded by \(Cm^2\log(m+1)+(m/2)\log(1+m)\). Dividing it by \(L/(m+1)\) makes it \(O(m^3\log(m+1)/L)\), which tends to zero under the second condition of WF19. Also \(L/(m+1)\to\infty\). Therefore its full exponent tends to minus infinity uniformly over the whole strength interval. This establishes WF20 with the stated supremum down to arbitrarily small positive strengths.

For \(M=L^\eta\) and \(m=\lfloor L^b\rfloor\), the two conditions reduce to \(3\eta<b\) and \(3b<1\), since the extra logarithm is negligible for a strict exponent inequality. Thus every \(0<\eta<1/9\) admits the author's stated choice of \(b\).

For the explicit example \(\eta=1/12\), \(b=3/10\), the Fisher term has power
\[
 \frac32\cdot\frac1{12}-\frac12\cdot\frac3{10}
 =-\frac1{40}.
 \tag{RW18}
\]
The negative exponent is asymptotic to \(-L^{7/10}/4\), while the positive term is \(O(L^{3/5}\log L)\). The latter is smaller by \(L^{-1/10}\log L\to0\). After one model-dependent tail threshold, the exponential is bounded by \(e^{-cL^{7/10}}\). The floor in \(m\) changes only harmless tail constants. This proves the precise WF22 rate.

The rate is in the actual defect. There is no proved defect upper bound permitting the replacement of \(L_R\) by \(\log R\) in a prescribed numerical schedule. Neither existence of a Binder-vanishing SQ subsequence nor the strength interval of an arbitrary diverging schedule has been inferred.

## RW10. Final scope and verification record

The mathematical advance under review is the entrywise finite posterior-covariance budget and its exact use inside the whitened Fisher trace, followed by an explicit all-order unfurled cumulant estimate and the existing finite FA lemma. The sources and the proof separate these contributions correctly. Equality of units is respected: OP was used because its explicit recursion and diagram costs were checked, not because of its unit number or acceptance label.

The accepted theorem concerns the original bulk diagonal Gaussian experiment and its exact covariance-matched Gaussian reference. It is a complete-output total variation statement within the quantified slowly growing window. It supplies no extension of small-strength inverse-likelihood bounds, no arbitrary informative-background zero-start theorem, and no microscopic plane calibration. Retained-boundary sufficiency and the forthcoming all-strength posterior-energy route are different obligations and were not used as premises.

No new numerical experiment, finite enumeration or checker was needed for this analytic review. The reviewer independently rebuilt the finite conditional expectations, matrix trace, factorial recursion, strict-cluster sums, tensor normalizations, fourth-root moment conversion, complete-record passage and growth exponents. Exact file hashes and fresh pinned OP body comparisons are recorded in the accompanying source ledger. The complete saved review was read back before freezing; the companion freeze record binds that final review and source ledger.

No mandatory repair was found. Adoption of this verdict must retain its same-SQ Binder-vanishing premise and all the preceding distinctions; none of the original positive-amplitude, field-law uniqueness or conformal-covariance gaps is declared closed.
