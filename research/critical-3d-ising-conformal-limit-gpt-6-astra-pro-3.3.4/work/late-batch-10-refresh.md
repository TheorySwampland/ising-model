# Late batch 10 refresh: local innovation and the actual Schur residual

2026-10-07. Bounded, independent source refresh by the author of ER, who did not author the peer SP paper. **The published SP1–SP18 deductions pass direct reconstruction. They make no substantive change to ER or to the open original problem.** The new six-point calculation is an explicit three-channel instance of ER20's exact OS null mechanism. Its cyclic-closure formula specifies the long-range distance still missing; it supplies no positive distance or controlled physical-source approximation.

## 1. Fixed sources and reading depth

Both peer files were retrieved through the GitHub plugin at main commit **b1ef5bcb74c3d31e812261248a0546358f0435d0**, with root-supplied tree **afd81fc0685c42cbde1cab6bb4c3b8110b086cc4**. Their complete source bytes were independently checked against the supplied Git blobs, including the Git object header. This investigator did not reconstruct the complete repository tree.

| Published source | Bytes / lines | Git blob | SHA-256 | Reading scope |
| --- | --- | --- | --- | --- |
| [3.3.3 local-innovation-schur-gap.md](https://github.com/TheorySwampland/ising-model/blob/b1ef5bcb74c3d31e812261248a0546358f0435d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-innovation-schur-gap.md) | 15,035 / 276 | 716cac7431c036762f480a10c45fe3ccfefe9494 | f2f0723cbec1390d5f27bb7ec841a241c5364b6406f36a05bc64c2e84d154d6a | Full-read, including all SP1–SP18 statements and proofs. |
| [3.3.3 review-local-innovation-schur-gap.md](https://github.com/TheorySwampland/ising-model/blob/b1ef5bcb74c3d31e812261248a0546358f0435d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-local-innovation-schur-gap.md) | 12,952 / 126 | 2225d940da00ac7b7e9488a456909fef8c225a5e | 31126bde81e177a71a37731c44df0af112bdd50092ccb6f7376bf15582ab99f6 | Full-read, all six review sections, including its adoption/source boundaries. |

The source copies are in scratch `batch10_late_peer/`; the exact paths, complete identities, retrieval scope, and verification record are in scratch `batch10_late_source.json`. Saving the fetched text initially introduced one extra final LF in each copy. Removing that byte was authorized by an exact match of the resulting byte count and Git blob, before writing the corrected scratch copy. No peer source was changed.

The peer review distinguishes its historical 14,840-byte author freeze from the adopted 15,035-byte paper. This refresh checks the published paper itself. It does not claim to have retrieved or independently compared that historical unpublished freeze. Nor does reading the peer source table count as a new full read of every dependency named there. The inherited native-space construction of ES and the GR spectral definitions retain their earlier batch-10 audit status. The local DLR, matrix, and approximation arguments below were directly reconstructed.

For the comparison, [ER](even-residual-certificate.md) is this investigator's prior authored work. Its entire ER20 section, including the strict-half-space and source-budget limitations, was reread directly, together with ER11–ER12, ER18–ER25 and the frontier discussion. ER, navigation and other old files were not edited by this refresh.

## 2. The ordinary three-channel lower bound is correct

SP1–SP3 move the three GR seeds from normal time one to the center \(o=(2,0,0)\). Let \(v=(q,s,b_0)\), \(v'=Tv\), and condition on the exterior of
\[
 S=\{o,o+e_1,o-e_1,o+e_2,o-e_2,o+e_0\}.
\]
All five seed edges are internal to \(S\). Every exterior nearest neighbor of \(S\) has normal time at least one, so the finite DLR means \(m_i=E[v_i'\mid\sigma(S^c)]\) and innovations \(\xi_i=v_i'-m_i\) are actual bounded cylinders in the stated positive algebra. The finite-set DLR kernel makes the means depend only on the finite nearest boundary. No conditional independence of infinite half-spaces is required.

For complex \((a,b,c)\), the five nonconstant edge coefficients of \(aq'+bs'+cb'_0\) are \((a+b)/2\) twice, \((b-a)/2\) twice, and \(c\). Directly,
\[
 2|(a+b)/2|^2+2|(b-a)/2|^2+|c|^2
 =|a|^2+|b|^2+|c|^2.
\]
The five distinct Walsh monomials are orthogonal to each other and to constants under the uniform law on the six spins. Sharing a central spin does not change that identity. There are five internal edges, hence \(6\cdot6-5=31\) distinct edges touching \(S\). The manuscript's conservative bound \(36\) is valid. Its density comparison therefore gives, at every exterior configuration,
\[
 \frac{d\mu_S^\omega}{d\mu_{\rm unif}}\ge e^{-72\beta_c}=:\eta,
 \qquad
 E[\overline\xi_i\xi_j\mid\sigma(S^c)]\succeq\eta I_3.
\]
The passage from the scalar inequality to the complete matrix inequality uses the best approximation by a complex constant. It covers signed and complex linear combinations and is stronger than three separate diagonal bounds. Centering only changes the constant term. The finite zero-field kernel also preserves the even parity of the means and innovations. Ordinary conditional orthogonality gives SP9 without any sign condition on the exterior-induced fields.

## 3. That same positive ordinary innovation is exactly OS null

For every positive-half cylinder \(A\), the reflected \(\theta\overline A\) is measurable outside \(S\). Thus conditional centering gives
\[
 E[(\theta\overline A)\xi_i]=0.
\]
Here \(\xi_i\) itself belongs to the positive cylinder algebra, so \(A=\xi_i\) is a legal test. Consequently
\[
 [\xi_i]_\theta=0,
 \qquad [m_i]_\theta=[v_i']_\theta=T[v_i]_\theta.
\]
This is precisely ER20 applied to the translated seeds. For the original time-one seeds, the conditional boundary would reach time zero. SP's one-step shift avoids that failure and must remain in the spectral comparison. The local conditioning operation need not commute with every translation: equality of its resulting vectors in the same native Hilbert space already determines every joint spectral pairing.

Writing the original joint matrix measure as \(M\), direct functional calculus gives
\[
 dM^m=\lambda^2dM.
\]
With \(dM/d\tau=\begin{pmatrix}d&c^*\\c&D\end{pmatrix}\), \(\tau=\operatorname{tr}M\), positivity implies \(c\in\operatorname{Ran}D\) and \(c^*D^\dagger c\le d\). For \(\lambda>0\), scaling the Moore–Penrose inverse gives
\[
 (\lambda^2D)^\dagger=\lambda^{-2}D^\dagger,
 \qquad d\mu_*^m=\lambda^2(d-c^*D^\dagger c)d\tau
 =\lambda^2d\mu_*.
\]
At \(\lambda=0\), the scaled matrix and its residual are zero, so the same identity holds without an injectivity assumption on \(T\). On \(W\subset\{\lambda\ge1/2\}\), it implies only
\[
 \tfrac14\mu_*(W)\le\mu_*^m(W)\le\mu_*(W).
\]
The \(\eta I_3\) in the ordinary covariance cannot be added to this spectral matrix. Its entire innovation spectrum has just been shown to vanish. Ordinary strict positivity and OS nullity are simultaneous properties of these actual Ising random variables.

The comparison with ER requires two distinct statements: legally replacing \(v'\) by \(m\) changes no OS vector at all; comparing either of them with the unshifted \(v\) introduces the explicit \(T\), hence \(\lambda^2\), factor. The peer paper keeps this distinction correctly. It does not produce a pure nearest-neighbor-bond null vector: the conditional means generally contain other local spin products.

## 4. The cyclic-closure interpretation is valid, but has no coefficient budget

SP15–SP16 add a useful exact formulation of the unresolved regression problem. Define
\[
 \mathcal S_{\rm aux}
 =\overline{\operatorname{span}\{T^nU_zs,T^nU_zb_0:n\ge0,z\in\mathbb Z^2\}},
 \qquad r=(I-\Pi_{\rm aux})q.
\]
The closed space is invariant under bounded self-adjoint \(T\). If \(x\perp\mathcal S_{\rm aux}\) and \(y\in\mathcal S_{\rm aux}\), then \(\langle Tx,y\rangle=\langle x,Ty\rangle=0\); hence it reduces \(T\). All tangential translations and their inverses occur among the generators, so it also reduces the \(U_z\). Its projection therefore commutes with the joint spectral projections. No negative power of the normal transfer is used.

For completeness, the singular spectral-regression step can be checked independently. Put \(f_\varepsilon=(D+\varepsilon I)^{-1}c\). The trace-one density makes \(f_\varepsilon\) bounded for each fixed \(\varepsilon>0\). On a positive eigenvalue \(t\) of \(D\), its error above the Schur minimum is exactly
\[
 \frac{\varepsilon^2|c_t|^2}{t(t+\varepsilon)^2}
 \le\frac{|c_t|^2}{t}.
\]
The sum of the upper bounds is \(c^*D^\dagger c\le d\), which is integrable against the finite trace measure. The kernel components of \(c\) vanish. Dominated convergence therefore attains the Schur infimum, globally and after any Borel cutoff.

The algebra of nonnegative powers of real \(\lambda\) and tangential Laurent monomials is unital, separates points, and is closed under complex conjugation on \([0,1]\times\mathbb T^2\). Stone–Weierstrass and finite-measure \(L^2\) density approximate each regularized coefficient by the permitted finite polynomials. The density matrix has operator norm at most one, so coefficient convergence controls the actual auxiliary vector norm. Since the auxiliary space reduces every \(\mathsf E(A)\), the same global orthogonal residual determines every window. These observations establish
\[
 \mu_*(A)=\|\mathsf E(A)r\|_\theta^2
 =\inf_{P_1,P_2}\|\mathsf E(A)(q-P_1(T,U)s-P_2(T,U)b_0)\|_\theta^2.
\]
The coefficients, supports and approximation degrees in this infimum are unrestricted. The proof gives neither a rate nor a uniform physical \(\ell^1\) bound. It therefore does not discharge the finite-source cost premise of GR/ES. Likewise, positivity of any fixed finite ordinary covariance matrix does not give a positive distance from this closed auxiliary space.

## 5. Consequences for ER and the remaining hypotheses

SP17's identity
\[
 d\mu_*=(1-\mathfrak a)d\mu_q,
 \qquad \mathfrak a=c^*D^\dagger c/d\in[0,1]
\]
on \(d>0\) is exact. A useful positive window estimate still requires both positive seed mass \(\mu_q(W)>0\) and a quantitative regression gap averaged over that same measure and window. Weighted primitive windows require the corresponding weight throughout the comparison. None of these inputs follows from SP's local ordinary coercivity. A relative lower bound with zero seed mass would provide no nonzero residual.

The relation to the batch is as follows.

| ER conclusion or open input | Effect of SP |
| --- | --- |
| ER20: legal finite conditional replacement preserves the actual OS class, Gram and response | Confirmed by a concrete simultaneous three-channel construction; the mandatory shift gives the stated spectral factor. |
| ER11–ER12 and ER18–ER19: the specified ordinary representatives retain contact-scale fluctuations or escape despite their OS behavior | Unchanged. SP has no probability-tail estimate for these growing source families. |
| ER23–ER25: bounded fixed-frequency nonlinear transfer at contact normalization | Unchanged. SP's linear conditional identity supplies no replacement for the controlled nonlinear argument. |
| Positive actual Schur window mass or bounded-cost finite-bond approximation | Still open. SP16 clarifies the unrestricted closed-space distance, without estimating it or its approximation cost. |
| Square uniform integrability, finite raw reflection norm, nonvanishing separated even-to-spin response | No new input. A finite local ordinary covariance lower bound controls none of these limits. |
| The prescribed non-Gaussian, all-real-mesh, full-moment conformal Ising scaling limit | No change in status. No new spin normalization theorem, fourth-amplitude lower bound, or special conformal covariance is supplied. |

**No additional hypothesis is adopted by this refresh.** In particular, no positive spectral seed mass, gap from the auxiliary closed space, uniform polynomial coefficient budget, square-UI statement, stronger spectral exponent, or continuum spin law is assumed as an established result. The exact ordinary innovation is removed from the relevant OS class; its conditional mean is where any new long-range response estimate would have to be proved.

No numerical checker was run for this refresh. The finite coefficient identity, edge count, conditional-density estimate, null calculation, singular Schur scaling and finite-measure approximation above were reconstructed analytically. A finite numerical spectrum would not resolve the missing critical window or uniform tail estimates. No new large research branch, forum action or commit was made.
