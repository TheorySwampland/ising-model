# Independent review of the raw-degree field-Hessian identities

Publication note: this reproduces the entire frozen review (14,366 bytes / 191 lines; SHA256 7a78e896c9ec0becb5a544a59cf0d90af94b73bb442eec44bd2283c452ab33e9; Git blob c8ef9018f3ca55045291ccf6e4a32bdd72a6f85d), with only this note added. Author adoption changes status/provenance only; no mathematical repair is required. Exact reading and participation boundaries remain as written. [Source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) accompany the complete chain.

2026-10-07 UTC. Ising 3.3.3. Non-author reviewer: audit_current_mixing. The author manuscript was read in full and remains unchanged.

**Decision: HF1–HF11 pass independent finite-algebra reconstruction. No mandatory mathematical correction is requested.** The fixed highest-degree coefficient class, lower-coefficient derivative, both Hessians, adjoints, repeated coordinate case, signed-pin scope and fixed-dimensional volume passage are correct as stated. The note proves identities; it does not establish the proposed all-layer mixed-block bound, a coordinate-sum frame bound, or a degree tail.

## 1. Exact target, source reading, and independence

| File | Exact identity | Reading in this review |
|---|---|---|
| audit-native/raw-degree-tail-probe/schur-field-hessian.md | 8,361 bytes / 119 lines; SHA256 c4bed2d0cf1207b16ce042489adea2ff5a023648af9f38b2517e2e6ac299b9cb; Git blob a6cbd7654161569aa0bba18468a1538de6cf9610 | Complete HF1–HF11 and all prose, finite scope, attribution and calibration limitations. |
| audit-native/raw-degree-tail-probe/single-coordinate-raising-certificate.md | 9,130 bytes / 165 lines; SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c; blob 69a97935846aab190f7358c29a066ba088aaea87 | All RA1–RA20 and their proofs reread. For HF, the necessary mathematical inputs are the flag bandwidth and spin-flip parity, not its separate coercivity estimate. |
| audit-old/raw-degree-tail-probe/raising-reordering-reduction.md | 16,266 bytes / 287 lines; SHA256 b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7; blob af4189eb18131f8afc080ee3d5d43c4a230fc33a | Entire text read for context; RY1–RY14, especially RY2–RY7, independently reconstructed for the dependency and convention check. This review is not a separate full certification of RY15–RY30, the DU consequence, or the earlier paired-defect theorem. |
| Earlier own independent RA review | audit-mixing/raising-certificate-review/review-single-coordinate-raising-certificate.md; 13,197 bytes / 204 lines; SHA256 0482ee8f73ce6fe533eca4b1639a2b3a91d8fdca4451222dc9e44d43ee4b26d8; blob 3809866615551f7e3e4fefb3c71692eb3cc6ea40 | Prior complete non-author audit retained. Its historical acceptance does not replace the fresh algebra below. |

The HF author and the RY author discussed mixed raising operators, as their manuscripts disclose. This reviewer was not a participant in deriving HF's field-Hessian identities and first received its completed frozen text for this independent review. Having earlier audited RA does not make this an author review of HF. The present calculation does not rely on the other branches' acceptance labels.

No numerical calibration was run or used. The scripts and JSON reports named in HF §4 were not independently audited here, and their reported floating-point maxima are not certified by this review. The author's explicit experimental qualifications are retained. No DSS theorem or external literature result is needed for HF1–HF11; their proof is finite-dimensional algebra.

## 2. The fixed coefficient quotient and analyticity

Let \(0\le i\le n\), and let \(V_i\) be the raw multilinear polynomial space. Full support implies that distinct multilinear spin monomials are linearly independent as functions in \(L^2(\nu)\); indeed every configuration has positive weight, and the monomials form a basis on the full cube. Thus any linearly independent raw basis has a positive Gram matrix.

For every finite real field \(h\), all tilted weights remain positive. In a fixed raw basis the Gram entries are finite sums of functions \(e^{h\cdot\sigma}\). The lower Gram is positive definite, so its inverse is real analytic locally at every \(h\). This gives global real analyticity in the sense asserted by the author: the formula is analytic in a neighborhood of each finite field, with no singular real field.

The affine class
\[
 p^0+V_{i-1}
\]
has fixed top coefficients. Its unique minimum is the vector \(p_h\) orthogonal to the entire lower space. Neither a field-dependent orthogonal basis nor its expansion coefficients are fixed during differentiation. A zero top class gives \(p_h=0\) and all identities trivially; a nonzero class gives a nonzero representative by full support. At degree zero the lower space is zero.

Multiplying the inner product by the scalar \(1/Z(h)>0\) leaves every orthogonal subspace and projection unchanged. In particular the same \(p_h\) minimizes both the unnormalized and normalized energies. This is why the two Hessians differ only through the explicit quotient by \(Z\), not through a second family of minimizing representatives.

## 3. Tridiagonal multiplication and the lower-coefficient derivative

For a fixed field, \(M_vf=\sigma_vf\) is self-adjoint and \(M_v^2=I\). Raw degree gives \(M_vV_j\subset V_{j+1}\). For \(p\in E_i\) and \(r\in E_j\), \(j<i-1\),
\[
 \langle M_vp,r\rangle_h=\langle p,M_vr\rangle_h=0
\]
because \(M_vr\in V_{j+1}\subseteq V_{i-1}\). The upper bandwidth follows directly from the raw degree. This proves the exact decomposition
\(M_v=C_v+B_v+C_v^*\)
with the author's conventions and with zero out-of-range layers.

Because \(p_h\) remains in the same affine class, \(\partial_vp_h\in V_{i-1}\). Differentiate its orthogonality against an arbitrary fixed \(r\in V_{i-1}\):
\[
 0=\partial_v\langle p_h,r\rangle_h
   =\langle \partial_vp_h,r\rangle_h
     +\langle M_vp_h,r\rangle_h.
\]
Therefore
\[
 \partial_vp_h=-P_{V_{i-1},h}M_vp_h=-C_v^*p_h.
 \tag{RH1}
\]
The last equality uses the bandwidth: the lower projection has only the \(E_{i-1}\) component. This proves HF5 without differentiating a field-dependent projection while incorrectly holding it fixed. All adjoints on the right are evaluated in the inner product at the current field.

The separate RA quotient-norm and conditional-variance theorem is not needed for RH1. In particular there is no hidden pin-dependent coercivity premise in this derivative identity.

## 4. First and second derivatives of the unnormalized minimum

At a fixed field suppress \(h\) from \(p_h\). Differentiating
\(F=\langle p,p\rangle_h\), the two derivative-of-\(p\) terms vanish by lower orthogonality. Hence
\[
 F_u=\langle p,M_up\rangle_h=\langle p,B_up\rangle_h.
\]
Differentiating the former expression directly and using RH1 gives
\[
 \begin{aligned}
 F_{uv}
 &=\langle p,M_uM_vp\rangle_h
       +2\langle M_up,\partial_vp\rangle_h\\
 &=\langle p,M_uM_vp\rangle_h
       -2\langle C_u^*p,C_v^*p\rangle_h.
 \end{aligned}
 \tag{RH2}
\]
Only the lower component of \(M_up\) can pair with \(\partial_vp\). This recovers HF6, including its factor two. There is no need to assume that a heat-bath generator preserves raw degree.

For the operator interpretation, it is useful to polarize before doing any cancellation. For two fixed coefficient classes, let \(p_h^a,p_h^b\) be their minimum representatives and \(F^{a,b}(h)=\langle p_h^a,p_h^b\rangle_h\). The calculation gives
\[
 F^{a,b}_{uv}
 =\langle p^a,M_uM_vp^b\rangle_h
  -\langle C_u^*p^a,C_v^*p^b\rangle_h
  -\langle C_v^*p^a,C_u^*p^b\rangle_h.
 \tag{RH3}
\]
Thus the subtracted operator is
\(C_uC_v^*+C_vC_u^*\), not twice a nonsymmetric operator on distinct input vectors.

Compression of the first term to \(E_i\) is
\[
 P_iM_uM_vP_i
   =C_u^*C_v+B_uB_v+C_uC_v^*
 \quad\hbox{on }E_i.
\]
Subtracting exactly the two terms in RH3 leaves
\[
 K_{uv}+B_uB_v,\qquad
 K_{uv}=C_u^*C_v-C_vC_u^*.
 \tag{RH4}
\]
Consequently HF8 is an operator representation of the Hessian bilinear form on the fixed top-coefficient quotient, identified with \(E_i(h)\) at the differentiation field. It is not merely a coincidental equality on one quadratic vector.

## 5. Adjoints, symmetry, and the repeated coordinate check

The adjoint relation \(K_{uv}^*=K_{vu}\) is immediate. The degree-preserving block of the commuting multiplication relation gives
\[
 (C_uC_v^*-C_vC_u^*)+
 (C_u^*C_v-C_v^*C_u)+[B_u,B_v]=0.
\]
The first two parentheses together equal \(K_{uv}-K_{vu}\). Therefore
\[
 K_{uv}-K_{vu}=-[B_u,B_v],
 \quad
 K_{uv}+B_uB_v=K_{vu}+B_vB_u.
 \tag{RH5}
\]
The common operator in RH5 is self-adjoint and symmetric under exchanging the field indices. This verifies HF7 and the symmetry required by HF8. A single \(K_{uv}\) at a nonzero field or in a biased pinned base law need not itself be self-adjoint; the preservation product is essential.

For \(u=v\), the compression of \(M_v^2=I\) is
\[
 C_v^*C_v+B_v^2+C_vC_v^*=I.
\]
Thus
\[
 K_{vv}+B_v^2=I-2C_vC_v^*,
\]
and RH4 gives exactly
\(F_{vv}=\|p\|_h^2-2\|C_v^*p\|_h^2\).
Both the sign and the coefficient agree with HF9. No convexity of the minimum energy is implied.

The RY1–RY14 conventions match these calculations. Its mixed block has the same order of indices and adjoints. Its reordering bound remains conditional on an additional all-layer block hypothesis; none of HF's identities proves that hypothesis.

## 6. Normalization, means, and connected covariance

Write
\[
 m_u=Z_u/Z,\qquad G_h(u,v)=\partial_vm_u,
 \qquad Z_{uv}/Z=G_h(u,v)+m_um_v.
\]
For \(N=F/Z\), ordinary quotient differentiation yields
\[
 N_{uv}=\frac1Z
 \{F_{uv}-m_uF_v-m_vF_u+(m_um_v-G_h(u,v))F\}.
 \tag{RH6}
\]
This exact formula distinguishes connected covariance from the raw two-spin moment. Substituting RH4 and the first derivative gives
\[
 N_u=\langle p,(B_u-m_uI)p\rangle_{\nu_h},
\]
\[
 N_{uv}=\left\langle p,
 \{K_{uv}+(B_u-m_uI)(B_v-m_vI)-G_h(u,v)I\}
 p\right\rangle_{\nu_h}.
 \tag{RH7}
\]
These are precisely HF10. The product contributes
\(-m_vB_u-m_uB_v+m_um_vI\); it does not remove the separate
\(-G_h(u,v)I\). Scalar shifts do not change the commutator of the \(B\)'s, so RH5 also proves that the full operator in RH7 is self-adjoint and symmetric in \(u,v\).

Two exact finite checks are informative and require no numerical calculation:

1. At degree zero, \(C_v^*1=0\), \(C_v1=\sigma_v-m_v\), \(B_v1=m_v\), and \(K_{uv}1=G_h(u,v)1\). A fixed constant has unnormalized energy \(c^2Z\) and normalized energy \(c^2\). RH7 gives zero normalized Hessian, with the covariance term canceling exactly.
2. For one spin with uniform base law and top representative \(p^0=\sigma\), put \(m=\tanh h\), \(q=1-m^2\). The minimizer is \(\sigma-m\); \(Z=\cosh h\), \(F=Zq=\operatorname{sech}h\), and \(N=q\). On \(E_1\), \(B=-m\), \(K=-q\), so RH4 gives \(F''=F(2m^2-1)\), while RH7 gives \(N''=q(6m^2-2)\). Direct differentiation of \(\operatorname{sech}h\) and \(\operatorname{sech}^2h\) agrees. In particular \(F''(0)<0\), consistent with the absence of a convexity claim.

These checks do not replace RH1–RH7, which cover all finite full-support laws and degrees.

## 7. Spin flip, arbitrary signed pins, and the DSS boundary

If the base law is invariant under simultaneous spin flip and \(h=0\), every vector in \(E_i\) has parity \((-1)^i\). Indeed the opposite-parity part of a degree-at-most-\(i\) polynomial lies in \(V_{i-1}\), and the orthogonal representative has zero such part. Multiplication reverses parity, so \(B_v=0\); also \(m_v=0\). Then \(K_{uv}=K_{vu}=K_{uv}^*\), and RH4/RH7 reduce to HF11:
\[
 F_{uv}(0)=\langle p_0,K_{uv}p_0\rangle_\nu,\qquad
 N_{uv}(0)=\langle p_0,(K_{uv}-G_{uv}I)p_0\rangle_\nu.
\]

The subsequent scalar Loewner formulation
\(-L_{uv}I\preceq K_{uv}|_{E_i}\preceq L_{uv}I\)
is therefore valid in the explicitly stated spin-flip, zero-field context. It is equivalent to the corresponding bound on the unnormalized Hessian for every fixed top coefficient class, since those minimum representatives fill \(E_i\). At a general field the Hessian identifies the complete self-adjoint operator \(K_{uv}+B_uB_v\), not an otherwise potentially nonsymmetric \(K_{uv}\) alone. The author retains this distinction.

Fixed pins of any signs are covered by taking the conditional law on the remaining unpinned coordinates as the new full-support base law. Pinned coordinates themselves are no longer among its free \(n\) variables. There is no need to obtain pins as a limit of \(h_v\to\pm\infty\), and no claim of uniformity in unbounded fields. The conditional base law typically lacks global spin-flip symmetry even at its field parameter \(h=0\), so HF11 must not be used there; HF8 and HF10 still apply without change.

HF's discussion of DSS is mathematically appropriate. Applying a field derivative to the original Ising law does not keep the minimizing polynomial fixed: RH1 gives an additional lower-coefficient response. Conversely weighting by \(p_h^2\) does not generally preserve a pair-Ising law with only linear fields. No linear-field covariance theorem has been shown here to bound the full Hessian in every raw layer, and none is invoked in its derivation. The remark about the old zero-field degree-one paired-defect application is attribution and context, not a premise used to prove HF1–HF11.

## 8. Fixed-dimensional limits and accepted scope

For a fixed finite observed set and any fixed finite pins, finite-energy positivity gives a full-support limiting observed law in the prescribed free-volume limit. Finite spin probabilities, including conditional probabilities after the fixed pins, converge; the pin event has a positive limiting probability. At any fixed finite field, their tilted finite sums, raw Gram matrices and lower Gram inverses therefore converge. The positive-definite limit prevents an inverse singularity.

Every object in the displayed identities is a finite matrix expression in these probabilities and the exponential field factors. Hence the identities pass to that fixed-dimensional limiting marginal. Equivalently, their derivatives are given by the finite formulas already established, so no unjustified exchange with a limiting infinite-dimensional derivative is needed. This does not permit growing the observed set or raw degree within that volume passage, nor supply a uniform all-field or all-layer estimate.

The accepted output is exactly the finite and fixed-dimensional-limit field-Hessian identities and their stated scope. The note neither resolves the mixed raising bound nor sums it over coordinates. It supplies no Jackson estimate, all-degree posterior tail, CP17, full boundary sufficiency, positive critical fourth amplitude, or non-Gaussian conformal scaling limit. No author or dependency file was edited.

