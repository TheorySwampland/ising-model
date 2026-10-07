# Field Hessians of minimum raw-degree energies

Reviewed derivation, 2026-10-07. Complete non-author review and root reconstruction passed. This note supplies a finite algebraic module for the old-unit branch's mixed-block reduction. It does not prove a bound on the mixed raising commutators. The quotient-norm theorem RA is frozen separately. The numerical experiments listed at the end calibrate formulas only and are not premises of any assertion below.

## 1. A fixed coefficient class and its minimum energy

Let \(\nu\) be any full-support probability law on \(\{-1,1\}^n\). For a real field \(h\), use first the unnormalized inner product
\[
 \langle f,g\rangle_h=E_\nu[e^{h\cdot\sigma}fg],
 \qquad Z(h)=E_\nu e^{h\cdot\sigma}.                 \tag{HF1}
\]
The raw spaces \(V_i\) consist of all multilinear polynomials of degree at most \(i\). They do not depend on \(h\). Let \(P_{i,h}\) be the orthogonal projection onto
\(E_i(h)=V_i\ominus_h V_{i-1}\).
Normalizing the inner product by \(Z(h)\) does not change these spaces or projections.

Fix a polynomial \(p^0\in V_i\), where only its class in \(V_i/V_{i-1}\) matters. Its unique minimum-norm representative and minimum energy are
\[
 p_h=p^0-P_{V_{i-1},h}p^0,\qquad
 F(h)=\min_{r\in V_{i-1}}E_\nu[e^{h\cdot\sigma}(p^0+r)^2]
     =\langle p_h,p_h\rangle_h.                     \tag{HF2}
\]
For \(i=0\), the lower space is zero. Full support makes every finite raw Gram positive definite; hence its inverse, \(p_h\), and \(F(h)\) are real analytic in every finite field. The coefficient class is held fixed during differentiation. In particular, neither the minimizing lower coefficients nor the orthogonal basis is incorrectly held fixed.

Write \(M_vf=\sigma_vf\). Relative to the raw flag it is exactly block tridiagonal, as in RA2. On the whole graded space define its creation, preservation, and annihilation parts by
\[
 C_v=\sum_{j=1}^n P_{j,h}M_vP_{j-1,h},\qquad
 B_v=\sum_{j=0}^n P_{j,h}M_vP_{j,h},\qquad
 M_v=C_v+B_v+C_v^*.                                  \tag{HF3}
\]
All operators in a displayed identity below are evaluated at the field at which the derivatives are taken. Define the degree-preserving mixed block
\[
 K_{uv}=C_u^*C_v-C_vC_u^*.                            \tag{HF4}
\]
In general a single off-diagonal block \(K_{uv}\) need not be self-adjoint. Always \(K_{uv}^*=K_{vu}\).

## 2. Exact differentiation, including the lower-coefficient response

Differentiate \(\langle p_h,r\rangle_h=0\) for every fixed \(r\in V_{i-1}\). Since the derivative of \(p_h\) belongs to the lower space, one obtains
\[
 \partial_{h_v}p_h
   =-P_{V_{i-1},h}M_vp_h=-C_v^*p_h.                 \tag{HF5}
\]
The last equality uses exact tridiagonality, rather than an assumption that a heat-bath generator preserves degree.

The envelope derivative and its second derivative are consequently
\[
 \begin{split}
 \partial_{h_u}F(h)&=\langle p_h,B_up_h\rangle_h,\\
 \partial_{h_u}\partial_{h_v}F(h)
  &=\langle p_h,M_uM_vp_h\rangle_h
      -2\langle C_u^*p_h,C_v^*p_h\rangle_h.
 \end{split}                                         \tag{HF6}
\]
All spaces and coefficients are real here. The corresponding symmetric bilinear identity follows by polarization in the fixed highest coefficient class.

The degree-zero block of \([M_u,M_v]=0\) gives
\[
 K_{uv}-K_{vu}=-[B_u,B_v].                           \tag{HF7}
\]
It follows that
\(K_{uv}+B_uB_v=K_{vu}+B_vB_u\) is self-adjoint. Indeed, compression of \(M_uM_v\) to \(E_i(h)\), followed by subtraction of the two lower-projection terms in HF6, gives the exact operator identity for the Hessian:
\[
 \boxed{\quad
 \partial_{h_u}\partial_{h_v}F(h)
       =\langle p_h,(K_{uv}+B_uB_v)p_h\rangle_h.
 \quad}                                              \tag{HF8}
\]
In particular this identity applies at a nonzero or mixed-sign field; it does not silently drop the preservation blocks.

For \(u=v\), \(M_v^2=I\) yields the useful check
\[
 \partial_{h_v}^2F(h)
      =\|p_h\|_h^2-2\|C_v^*p_h\|_h^2.             \tag{HF9}
\]
There is no assertion that \(F\) is convex in an individual field.

## 3. Normalized energy and the zero-field case

Let \(\nu_h=e^{h\cdot\sigma}\nu/Z(h)\), and write
\(m_u=E_{\nu_h}\sigma_u\), \(G_h(u,v)=\operatorname{Cov}_{\nu_h}(\sigma_u,\sigma_v)\).
The normalized minimum energy is \(N(h)=F(h)/Z(h)\).
Differentiating this ratio, with HF6 and HF8, gives
\[
 \begin{split}
 \partial_{h_u}N(h)
    &=\langle p_h,(B_u-m_uI)p_h\rangle_{\nu_h},\\
 \partial_{h_u}\partial_{h_v}N(h)
    &=\big\langle p_h,
        \{K_{uv}+(B_u-m_uI)(B_v-m_vI)-G_h(u,v)I\}
          p_h\big\rangle_{\nu_h}.
 \end{split}                                         \tag{HF10}
\]
The operator inside braces is self-adjoint by HF7. Its preservation-block product is not dropped for a pinned law.

If the base law is invariant under simultaneous spin flip and the derivatives are evaluated at \(h=0\), then \(B_v=0\) and \(m_v=0\). With \(G_{uv}=E_\nu\sigma_u\sigma_v\), this simplifies to
\[
 F_{uv}(0)=\langle p_0,K_{uv}p_0\rangle_\nu,
 \qquad
 N_{uv}(0)=\langle p_0,(K_{uv}-G_{uv}I)p_0\rangle_\nu.
                                                               \tag{HF11}
\]
Thus a proposed all-layer bound
\(-L_{uv}I\preceq K_{uv}|_{E_i}\preceq L_{uv}I\)
is exactly a bound on the second field response of these minimum raw-degree energies. It is not a consequence merely of the same bound on the covariance of two individual spins.

For example, differentiating a scalar expectation in a linear external field permits the usual Ising response tools. HF5 shows that the minimum polynomial also changes with the field. Its lower-coefficient response contributes the subtraction in HF6. Alternatively, viewing \(p_h^2\nu_h\) as a nonnegative change of measure produces a polynomial-weighted law, which need not be an Ising law with a linear external field. Neither description licenses using a linear-field DSS statement as an all-layer Hessian bound without a further proof.

At degree zero, \(K_{uv}|_{E_0}=G_h(u,v)I\); the normalized minimum energy of a fixed constant is itself constant, and HF10 gives zero as required. At degree one in the original zero-field ferromagnet, the old-unit branch identifies \(K_{uv}\) using the already published source-clearing contraction in `work/paired-defect-contraction.md`. That identification, and the whole-flag reciprocal duality, are recorded in that branch's finite reduction. They are not claimed anew here.

## 4. Fixed finite scope and calibration

HF1–HF11 hold for every finite full-support law, every raw degree, and every finite real field. They hold in particular for any observed marginal of a finite Ising graph and after fixed pins. At fixed finite observed set, they pass through free-volume limits by finite energy and convergence of the finitely many raw Gram entries and their inverses. This statement does not permit changing an arbitrary degree or the observed set during that fixed-dimensional passage.

The following separate scripts perform only finite numerical calibration:

- `check_mixed_commutator.py` and `mixed-commutator-calibration.json`: 48 zero-field finite pair-ferromagnet models, including hidden spins, all coordinate pairs and raw layers. The models have between three and six observed spins. The observed maximum of \(\|K_{uv}\|/G^{\rm original}_{uv}\) is \(1+7.9\times10^{-9}\), with the excess over one occurring at very small correlations and consistent with floating-point error; this is not a certified interval calculation.
- `check_mixed_commutator_pins.py` and `mixed-commutator-pins-calibration.json`: 50 six-observed/two-hidden finite pair-ferromagnets, each with four specified pin choices, including mixed-sign pins. All raw layers of the remaining observed spins are checked. The maximum of the same ratio is \(1+8.8\times10^{-11}\). Pairs with original correlation below \(10^{-12}\) are excluded from this ratio report.

These experiments do not prove the proposed bound even for one untested graph, and do not prove any result about the growing critical lattice. The open requirement remains a uniform all-layer, all-allowed-pinning mixed-block estimate (or another bound on the coordinate-sum frame). This note proves only the field-Hessian identities and their finite/volume-limit scope; it does not prove a raw-degree tail, CP17, full boundary sufficiency, F, or the original non-Gaussian conformal limit.


## Adoption record

The frozen author is 8,361 bytes / 119 lines, SHA256 c4bed2d0cf1207b16ce042489adea2ff5a023648af9f38b2517e2e6ac299b9cb, Git blob a6cbd7654161569aa0bba18468a1538de6cf9610. [Complete review](review-schur-field-hessian.md) and [root chain review](review-raw-degree-operator-chain.md) are attached. Adoption changes only opening status and this provenance record; all displayed mathematical statements, proofs, hypotheses and limits are unchanged. No mandatory mathematical correction was found. The exact original calibration scripts and full outputs named in Section 4 are archived under [input/raw-degree](../input/raw-degree/README.md). They remain finite floating-point examples, with no uniform mixed-block conclusion.

The [source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) record exact author/reviewer identities, participation and actual reading scope. All-layer/all-allowed-pinning frame control, a full posterior tail, CP17 and the original non-Gaussian conformal limit remain open.
