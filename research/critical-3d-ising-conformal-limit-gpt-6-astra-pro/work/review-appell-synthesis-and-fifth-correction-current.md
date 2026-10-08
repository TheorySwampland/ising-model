# Independent review: adjacent-layer Appell budgets and exact mask-strength transfer

Reviewer: survey_geometry, Ising 3.3.1, 2026-10-08. This is a complete non-author mathematical and dependency review of the frozen current AS manuscript, not a numerical test or an independent priority claim.

**Verdict: PASS for AS1–AS21 and their stated finite and ordered-limit scopes. No author correction is requested.** Same-law Appell synthesis and the same-mask H35 estimate are already published peer results. The additional adjacent-metric bound, original-hidden-pin gap verification and exact mask-strength composition are correct with the manuscript's qualifications. Neither this review nor the author closes the growing-degree posterior tail or the original non-Gaussian conformal-limit problem.

## 1. Exact object, independence and reading boundary

The reviewed author is peer-read/appell-synthesis-and-fifth-correction-current.md: 22,528 bytes, 302 LF lines, SHA256 e5ac58c061f5b95afdf5e4fa8a4138e541d138bf86cebf6fb92fdac84a2debca, Git blob aa6de87d1a0b82d5889abd0a06f7f2f9e0da3a59. Its source manifest is 9,725 bytes, SHA256 e6983ccd993044e36530c4af238f0b7995c922079c9323ac50c3c8196a56ad62, blob dfbcbe53312b74a2fa8e4af1d113a7c14af61f42. Both were read completely. I recomputed all ten source identities. For the four own sources claiming published identity, I also compared cache bytes to the immutable locally installed Git objects at the stated 8da58aa commit: all matched.

I completely read the earlier 18,378-byte snapshot and then the complete current overlay. They remain distinct historical objects. I am not an author of AS. I previously independently reviewed FS; I authored the earlier CJ exploration, so CJ is only a disclosed historical comparison, not an independently reviewed premise.

Fresh reading comprised:

- CR1–CR13 and the full arbitrary-pin influence argument in the exact 8d3 CR cache. The remainder of the 418-line file was not freshly re-audited here.
- The complete d8 DS proof and complete current 8d3 raising-reordering and single-coordinate-raising files.
- All three exact c70 files named by AS: AP1–AP19 and scope sections, the complete RAP review, and FI1–FI5. Their complete quintic companion and coordinating review were not read for this task and are not AS premises.
- The complete UB author, with UB9–UB12, record bounds and strength restrictions reconstructed. FS feature and correction definitions were reopened against the retained complete independent FS review.
- The complete BR author and independent review had just been read and reconstructed in the immediately preceding SQ/H review, including BR's actual H-regular hypothesis. That bounded audit is retained; no new whole audit of BR's historical primary sources is asserted.
- The original DSS v3 finite setup and Theorem 1.1 were directly reopened at https://arxiv.org/html/2107.09243v3 . I checked infinite-pin admissibility and the single-pin specialization. This is a fresh statement/applicability check, not a fresh full DSS proof audit.

The adjacent JSON gives exact source identities and separates these scopes. All repository/peer files were read-only. No numerical experiment, checker rerun, assembly or remote mutation was performed.

## 2. AS1–AS5: derivative recursion without Appell orthogonality

The square-free nilpotent algebra correctly indexes unordered distinct features. The denominator in AS1 has constant coefficient one and is independent of the spin coordinate differentiated. Differentiation gives a factor \(t_i\); because \(t_i^2=0\), only denominator coefficients not containing \(i\) survive. They are the original law's marginal coefficients on the remaining coordinates. Hence
\[
\partial_i W_S^\nu=\mathbf1_{\{i\in S\}}W_{S\setminus\{i\}}^\nu
\]
holds with the law fixed. It is not a derivative of a conditioned law.

Expectation of the generating function is one. Consequently \(J_k a\) is centered for \(k\ge1\), although different Appell degrees need not be orthogonal. With binary conditional mean \(m_i\), the exact heat-bath Dirichlet summand is \((1-m_i^2)(\partial_iF)^2\). Replacing this factor by one has the required upper-bound direction.

Each derivative coefficient vector lies in the same whole-law degree-\((k-1)\) space, with zeros for sets containing \(i\). Every unordered \(k\)-set occurs exactly \(k\) times, giving
\[
u_k:=\|J_k\|^2\le k g^{-1}u_{k-1},\qquad u_0=1.
\]
Thus \(u_k\le k!g^{-k}\). The \(k=1\) step correctly allows constant derivatives. For \(k>|B|\), the coefficient space is zero. No degree-preserving generator or degree-proportional spectral gap is assumed.

## 3. AS6–AS7: observed gap after original hidden pins

DSS allows the claimed original hidden pins. Encode every other pin in the arbitrary background field, put its value at the varied coordinate \(j\) equal to zero, and take the nonnegative comparison field to be infinite only at \(j\). At every site at least one of the background magnitude and comparison field is finite, as Theorem 1.1 requires. The change in conditional mean at \(i\) is at most \(2G_{ij}\) in the original zero-field model. Dividing by two gives binary total-variation influence at most \(G_{ij}\).

Later observed pins are simply additional background pins. No row bound over hidden or previously pinned sites is needed. Absolute conditional means may become large, but AS4 only needs conditional variance at most one.

The influence matrix need not be symmetric. Its symmetric entrywise majorant has both row and column sums at most \(q\). Summing the disagreement drift of rate-one-per-site heat baths uses the column bound:
\[
\frac{d}{dt}E\,d_H(X_t,Y_t)\le-(1-q)E\,d_H(X_t,Y_t).
\]
Lipschitz contraction applied to every nonconstant eigenfunction forces all nonzero eigenvalues of the finite reversible generator to be at least \(1-q\). This proves the precise Poincare normalization.

For fixed observed sites and finitely many original pins, finite free-volume covariances are bounded by the original infinite covariance. Uniform finite-energy positivity makes pinned marginal limits well defined. The finite-dimensional Poincare inequality passes with the same constant. No estimate \(|m_i|\le q\) after external pins is used, and pinned Appell polynomials must be recomputed from their actual law.

## 4. AS8–AS10: adjacent metric and one-factor saving

DS requires bounded original degree/couplings and the original zero-field class. Original pins induce fields bounded by the sum of incident original couplings. This is not an extension to extra unbounded original magnetic fields. Section 3 continues section 2's original zero-field setting.

Projecting \(J_ka\) onto \(E_k\) changes only lower-degree terms, preserving leading coefficients \(a\). DS therefore gives \(S_k=T_k^*T_k\succeq c^kI\); contraction of projection and AS5 give \(S_k\preceq k!g^{-k}I\). Full support supplies the quotient dimension and bijectivity.

For \(x=T_{k-1}b\), the highest coefficients of \(\sigma_vx\) are \(I_{v,k}b\). Degree-\((k-1)\) monomials containing \(v\) drop degree, while lower terms cannot reach degree \(k\). Thus
\[
A_{v,k}=T_kI_{v,k}T_{k-1}^{-1}.
\]
Crucially,
\[
T_{k-1}^{-1}(T_{k-1}^{-1})^*=(T_{k-1}^*T_{k-1})^{-1}=S_{k-1}^{-1}.
\]
Together with \(\sum_v I_{v,k}I_{v,k}^*=kI\), this proves
\[
N_k\preceq k c^{-(k-1)}T_kT_k^*,\qquad
\|N_k\|\le k\,k!\,c^{-(k-1)}g^{-k}.
\]

The saving is relative to the coarse peer AP15 route through the full drop frame, which uses \(c^{-k}\). It is not a saved factor for the full drop frame or a claim to dominate every peer refinement; AP17's improved first-layer starting estimate remains separately available.

## 5. AS11–AS12: swapped mixed block and diagonal cost

For \(h_v\in E_r\), the synthesis \(A(h)=\sum_vC_vh_v\) satisfies \(AA^*=N_{r+1}\). Hence the first mixed quadratic form is bounded by \(\|N_{r+1}\|\sum_v\|h_v\|^2\).

For the second block, define
\[
(Th)_{uv}=C_v^*h_u,\qquad (Sz)_{uv}=z_{vu}.
\]
The swap \(S\) is a self-adjoint isometry, and \(B_{uv}=C_vC_u^*\) is \(T^*ST\). Moreover
\[
\|Th\|^2=\sum_u\langle h_u,N_rh_u\rangle.
\]
Therefore \(\|B\|\le\|N_r\|\). This independently verifies the author's termwise Cauchy argument and its index order. Positivity of \(B\) is not required.

Each \(C_v\) is a direct sum of contraction blocks of \(M_v\). Thus both \(C_v^*C_v\) and \(C_vC_v^*\) are positive contractions. Their difference lies between \(-I\) and \(I\); deleting the diagonal costs at most \(\sum_v\|h_v\|^2\), with no coordinate-count factor.

AS11 follows, and \(n_3=18c^{-2}g^{-3}\), \(n_4=96c^{-3}g^{-4}\) give AS12. Self-adjointness is \(K_{uv}^*=K_{vu}\), without spin flip. This is a fixed-degree summed bound, not entrywise domination by \(G_{uv}\). The factorial growth does not prove the reciprocal-series divergence needed for the cited Jackson-tail criterion.

## 6. AS13–AS15: H35 uses one actual spin law

For the unpinned odd target, spin flip eliminates the even layers. Residualized cubic features span \(E_3\), and their exact Gram inversion gives \(Z_3=\psi^TS_3^{-1}r_3\). The fifth Appell features are the FS features, including the fourth-cumulant-times-linear correction. They are not merely Gaussian pair-Wick polynomials.

Since \(Z_3\) is orthogonal to every observed linear spin,
\[
H_{35}^TS_3^{-1}r_3
=\big(\langle W_S,Z_3\rangle\big)_{|S|=5}
=J_5^*Z_3.
\]
The spin law, projection spaces, Gram matrices and Appell denominator are identical throughout. AS5 gives
\[
\|h_5\|_{\ell^2}^2\le120(1-q)^{-5}\Delta_B.
\]
No independent-expectations step or mask-size factor remains. For \(|B|<5\), the fifth vector is empty even when the cubic increment is positive; this is essential to the fifth-power tilt.

Peer FI4 supplies the corresponding operator estimate via the isometry of cubic residualization, and is correctly credited. CJ remains a valid weaker historical estimate; its \(M^2\) factor is no longer a current unresolved obstruction. AS15 alone controls neither the direct sixth-cumulant contribution nor a growing-degree tail.

## 7. AS16–AS21: countable atom tilt and distinct scale sets

At fixed \(N\), \(\sum_xr_x=L_N<\infty\). The rational-odds mask is finite almost surely, and
\[
P_a(B)=Z_a^{-1}a^{|B|}\prod_{x\in B}r_x
\]
is its exact mass on each finite subset. Such subsets form a countable family. Nonnegative atom sums give AS18, while
\[
\log(Z_b/Z_a)\le(b-a)\sum_xr_x
\]
follows termwise from the logarithmic product ratio.

The functional \(1_{\mathsf G}\|h_5\|^2\) does not depend on observation strength and vanishes below cardinality five. Consequently \((a/b)^{|B|}\le(a/b)^5\) on its support. AS15 then gives AS19 without any product of unrelated expectations. The spin law, target and Gaussian source normalization remain fixed.

UB11, after its own compact-target conversion, is exactly
\[
E_b[1_{\mathsf G}\Delta_B^f]/V_f
\le C_fb^3\big[(1+b^2)\delta_f^{8/13}+b/L_N+(N/\lambda_N)^2\big].
\]
The tilt leaves \(b^{-2}\) after division by \(a^5\). Setting \(b=a+L_N^{-1}\) gives exponential factor \(e\). The author correctly halves the available strength cap and chooses a strength-independent large-\(N\) threshold to keep \(b\) within the original theorem. Since \(W_N\asymp N^3\), \(\lambda_N\le CN^2\), one has \(L_N\ge cN\).

On UB susceptibility records, \(\lambda_N\ge cN^{4/3}\), so \(N/\lambda_N\to0\). Thus AS20's fixed-positive-strength small-defect conclusion is valid on those records. It is not asserted on arbitrary scales.

BR5 instead uses its actual axial \(H\)-regular hypothesis and bounds the complete cubic increment by \(C_fb^3V_f(\delta_f^{2/3}+N^{-1})\). Nonnegativity bounds the good part and yields AS21. No intersection or identification of the two favorable scale sets is assumed. A fixed compact nonnegative target retains its original \(V_f,\delta_f\), while the mask remains Gaussian. Scalar source comparison does not identify different current laws or projection increments.

For variable \(a_N\to0\), AS21 only forces decay if
\[
\frac{\delta_{f,N}^{2/3}+N^{-1}}{(a_N+L_N^{-1})^2}\to0.
\]
Merely \(a_N\to0\) and \(\delta_{f,N}\to0\) is insufficient for that inference. The analogous qualification applies to the explicit AS20 bound. Neither estimate provides an unconditional positive defect or gain.

## 8. Ordered limits, attribution and remaining gaps

Finite identities are proved before outer-volume limits. On a fixed mask, finite full support and uniform DS lower metrics ensure continuity of the needed inverses under finite-marginal convergence. At fixed \(N\), Gaussian targets pass through summable source cutoffs; compact targets already have finite lattice support. Goodness uses the same infinite original covariance majorant, so good masks are uniformly good in finite free boxes.

The full fixed-scale mask is finite almost surely; increasing observation windows eventually contain every selected site and feature. On good masks, AS15 supplies the dominating bound \(K_5V_f\). Finite free-box variances are bounded by infinite variances for the nonnegative sources in use. These are fixed-scale passages, preceding the specified scale limit; no uniform rate for arbitrary shrinking-strength schedules is inserted.

The source overlay accurately credits AP9, AP15–AP18 and FI4, and preserves the peer review's historical-versus-current author identity. Its separate complete quintic manuscript and coordinating review were not substituted for an audited premise. The existing O1–O5 conjunction, positive ordinary-fold connector amplitude, native prediction lower interface and full posterior tail all remain open under this result.

No mathematical revision was required. This review and JSON are scratch records; the author and all repository files remain unchanged.
