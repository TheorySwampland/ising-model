# Root review of the raw-degree operator chain

Publication note: this reproduces the entire frozen review (16,877 bytes / 159 lines; SHA256 b3d1b131f58f6f2c23ceab38e34424f2f16f1199434a566aeed547c477a4d6f3; Git blob 2fd27be65a4d848f41102c6059289d4fd92c0573), with only this note added. Author adoption changes status/provenance only; no mathematical repair is required. Exact reading and participation boundaries remain as written. [Source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) accompany the complete chain. Root additionally read the complete 191-line HF non-author review, SHA256 7a78e896c9ec0becb5a544a59cf0d90af94b73bb442eec44bd2283c452ab33e9, and verified that its frozen object was unchanged.

2026-10-07 UTC. Unit Ising 3.3.3. This is a complete root reconstruction of RY1–RY30 and HF1–HF11, together with their precise interfaces to the separately fully reviewed DU and RA notes. The frozen authors and all peer sources remain unchanged. No mandatory mathematical correction was found.

The unconditional outputs are finite Hilbert identities, a single-coordinate coercivity certificate, and the specified unpinned first-layer application of an existing actual ferromagnetic four-point contraction. The passage to a growing full-form degree weight remains conditional on an all-layer, all-allowed-pinning frame or mixed-block bound. That missing input is not supplied by the ordinary Dobrushin gap, the earlier coefficient-Schur estimate, the first-layer calculation, or numerical examples.

## 1. Exact objects, reading scope and participation

| Frozen object | Exact identity | Direct root scope |
|---|---|---|
| DU, audit-old/raw-degree-tail-probe/down-up-flag-reduction.md | 16,999 bytes / 260 lines; SHA256 2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5; blob 27bf161e1f034decd3925161021e6002cad9a15a | Complete author and complete separate root review; the latter's v2 only repairs a LaTeX spacing backslash. |
| RA, audit-native/raw-degree-tail-probe/single-coordinate-raising-certificate.md | 9,130 bytes / 165 lines; SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c; blob 69a97935846aab190f7358c29a066ba088aaea87 | Complete author, full 204-line current-mixing non-author review, and independent quotient-norm reconstruction. |
| RY, audit-old/raw-degree-tail-probe/raising-reordering-reduction.md | 16,266 bytes / 287 lines; SHA256 b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7; blob af4189eb18131f8afc080ee3d5d43c4a230fc33a | Complete author, every RY1–30 identity and argument, and complete native review162. |
| HF, audit-native/raw-degree-tail-probe/schur-field-hessian.md | 8,361 bytes / 119 lines; SHA256 c4bed2d0cf1207b16ce042489adea2ff5a023648af9f38b2517e2e6ac299b9cb; blob a6cbd7654161569aa0bba18468a1538de6cf9610 | Complete author, every HF1–11 differentiation, field/normalization term and finite-volume qualification. |
| DF, audit-native/raw-degree-tail-probe/down-up-source-and-drop-frame.md | 11,956 bytes / 156 lines; SHA256 e8844c999f04b3e9a8eb67cd7ba293ac788319f2913697a4675e0296496a79fb; blob c7916b9d96c169dce857872244f5302c1af857ce | Complete checkpoint and its finite assignment-complex/frame calculations. The author's scoped primary reading is not relabeled as root's full paper audit. |

Root proposed a quotient-space route before native wrote RA; native completed its proof independently and current-mixing supplied the complete non-author review. Native's RY review accurately discloses authorship of RA and participation in earlier discussions. It is a complete recalculation of RY, not a wholly nonparticipant audit of every shared ingredient. This root review supplies a separate reconstruction of the entire RY/HF chain while retaining those participation boundaries. No acceptance label is substituted for a proof.

Root directly reread all 189 lines of the published own paired-defect-contraction.md, 12,771 bytes, SHA256 081428341cc4d66bddffe11aa16f2b7fb2da3460b8f6b6119f2f93bf8df9bdff, blob 78faee3e63f61f4980f6e46d02acffaf2da3bc57. RY uses only its finite Theorem 1, exact source rows and fixed-finite-probe volume passage. Its conditional conformal section supplies no premise. The full historical current-deletion and peer field-curvature source chain was not reopened in this batch; its attribution remains in that published proof.

The actual retained-law interfaces were checked directly in CR1–CR13. Root also directly opened the Wu Theorem 2.1 statement and TV Dobrushin definition, DSS Theorem 1.1 and its signed/infinite-field scope, and the Hopkins Theorem 3.6 statement. These were hypothesis/statement checks, not new full primary-proof audits. The finite algebra below requires no additional imported theorem. DF's other literature items retain exactly the author's narrower reading scope.

## 2. The one-coordinate statement and the coordinate sum are distinct

Let V_i be all raw multilinear polynomials of degree at most i, E_i=V_i⊖V_{i−1}, and P_i its orthogonal projection in a full-support binary law. Multiplication M_v by σ_v is a self-adjoint involution with exact flag bandwidth one. Define A_{v,i}=P_iM_vP_{i−1}, D_{v,i}=(V_{i−1}+M_vV_{i−1})∩E_i. Unique highest coefficients give range A_{v,i}=D_{v,i} and ker A_{v,i}=D_{v,i−1}.

RA's lower singular-value argument uses two genuine quotient norms. For a representative b depending on the other coordinates, the input minimum allows lower corrections a+σ_vc; the output minimum allows σ_v(b−d₁)−d₀. Conditional squaring bounds the latter below by c_v times the no-v lower-degree minimum. The input minimum is at most that same minimum by choosing c=0. The comparison therefore has the claimed direction:

\[
c_vP_{D_{v,i}}\preceq A_{v,i}A_{v,i}^*\preceq P_{D_{v,i}}.
\tag{RC1}
\]

The diagonal block B_{v,i}=P_iM_vP_i preserves the two complementary drop subspaces, from the adjacent block of M_v²=I. Consequently AA*=(I−B²)P_D and its complementary raising square is (I−B²)P_{D^\perp}; both imply ||B||≤√(1−c_v). For a spin-flip law E_i has parity (−1)^i, so B=0 and AA*=P_D exactly. None of these single-coordinate facts bounds their sum by Ci.

For the actual original retained set T, CR's original normalized DSS majorant and spin-flip/FKG give c_v≥1−q², uniformly under further pins within T. The original row includes already pinned coordinates. An arbitrary biased product law has zero influence row yet may have arbitrarily small spin variance, so the actual CR argument cannot be replaced by a row bound alone. Fixed bounded-degree Ising finite energy gives the separate weaker sech²(DJ*) bound when its stated field assumptions apply.

## 3. General pinned reordering, without a dimension loss from means

On the whole flag put C_v=Σ_i A_{v,i}, B_v=Σ_i B_{v,i}. The degree blocks of the commuting involutions give C_v²=0, C_vB_v+B_vC_v=0, C_v*C_v+C_vC_v*+B_v²=I and the three mixed identities RY4. With K_{uv}=C_u*C_v−C_vC_u*,

\[
K_{uv}^*=K_{vu},\quad K_{uv}-K_{vu}=-[B_u,B_v],\quad
K_{vv}=I-B_v^2-2C_vC_v^*\preceq I.
\tag{RC2}
\]

Thus the complete matrix (K_{uv}) is self-adjoint on a coordinate direct sum even in a pinned law. An individual off-diagonal block need not be self-adjoint. The diagonal bound discards negative squares in the correct direction; it introduces no n times a bound on ||B_v||².

Suppose, as an additional hypothesis, the off-diagonal block form on ⊕_v E_r is at most L_r I. For A_r(h_v)=Σ_v C_vh_v, reordering its Gram gives

\[
\begin{split}
\|A_rh\|^2
&=\sum_{u,v}\langle C_v^*h_u,C_u^*h_v\rangle
 +\sum_{u,v}\langle h_u,K_{uv}h_v\rangle,\\
\sum_{u,v}\langle C_v^*h_u,C_u^*h_v\rangle
&\le\frac12\sum_{u,v}(\|C_v^*h_u\|^2+\|C_u^*h_v\|^2)
 =\sum_u\langle h_u,N_rh_u\rangle,
\end{split}
\tag{RC3}
\]

where N_r=Σ_v A_{v,r}A_{v,r}*. Renaming indices verifies the equality of square sums. The first expression need not be positive; only its upper bound is used. Since A_r A_r*=N_{r+1}, equality of the two Gram norms gives

\[
N_i\preceq\left[\sum_{r<i}(1+L_r)\right]I,
\qquad \sum_vP_{D_{v,i}}\preceq d_iI,
\quad d_i=c_0^{-1}\sum_{r<i}(1+L_r).
\tag{RC4}
\]

This proves RY11/17 for general pins. A scalar symmetric majorant ||K_{uv}||≤ℓ_{uv}, row sum≤L_r, is sufficient by 2ab≤a²+b²; it is not asserted to follow from an ordinary influence bound.

## 4. The full Dirichlet form and the exact divergence requirement

DU's restriction banding is exact: a global E_i vector restricted at one pinned coordinate has only local degrees i−1 and i. Test against a local polynomial of degree≤i−2 times the pin indicator to prove this. Restrictions of adjacent global layers overlap at only one local degree, and their weighted cross term averages to their original zero inner product. All other cross terms have disjoint local degrees. Thus the averaged weighted restriction identity holds for every f, with loss Δλ_i D_i(f_i), where nD_i=Σ_v||P_{D_{v,i}}f_i||². The averaged pinned heat-bath energy is exactly (n−1)/n of the original energy.

If the same gap g₀, c₀ and L_r bounds hold throughout the entire allowed pinned class, dimension induction therefore gives

\[
\mathcal E_\nu(f)\ge\sum_i\lambda_i\|P_if\|^2,
\quad \lambda_i=g_0\sum_{j\le i}d_j^{-1}.
\tag{RC5}
\]

Indeed the averaged induction coefficient is (nλ_i−d_iΔλ_i)/(n−1). Combining with the gap using weights (n−1)/n and 1/n makes it exactly λ_i. Negative intermediate coefficients cause no problem. The n=1 case holds because d₁≥1. The top local layer n is absent and DU's exact drop D_n=||f_n||² handles that endpoint before any upper estimate.

The optional product recurrence d_iΔλ_i=bλ_i+ag₀, b=1−a∈(0,1), gives λ_i=(ag₀/b)[∏_{j≤i}(1−b/d_j)^(−1)−1]. Weights (n−1)/(n−1+a) and a/(n−1+a) verify the same full form. Because d_i≥1, the logarithm of this product is bounded above and below by constant multiples of Σ_i1/d_i. Hence both constructions yield growing weights precisely when that reciprocal series diverges.

Bounded L_r is sufficient, and L_r=O(log(r+2)) is already enough through d_i=O(i log(i+2)). A bound merely exponential in degree does not suffice. The exact trace i·dim E_i of the frame gives its average eigenvalue, not the required maximum. The old DS coefficient-Schur lower bound is a different object and does not close this step.

The resulting approximation inequality is a full-form assertion ||Q_k f||²≤λ_{k+1}^{−1}〈f,Hf〉. On mean-zero space it is equivalent to Q_kH^(−1)Q_k≤λ_{k+1}^{−1}I, the inverse of the true Dirichlet Schur complement after eliminating all lower degrees. A compressed inequality for Q_kHQ_k would not substitute for it. Even a future proof of RC5 for the actual law would leave the separate identification of arbitrary fixed-degree coefficients with fixed macroscopic noisy tests in CP17.

## 5. Exact scope of the actual first layer

For an unpinned zero-field ferromagnetic marginal and signed linear h,k, removal of the two constant intermediate terms gives

\[
\langle h,K_{uv}k\rangle=G_{uv}\langle h,k\rangle+
\kappa_4(h,k,\sigma_u,\sigma_v).
\tag{RC6}
\]

The already published paired-defect contraction gives 0≼−κ₄(·,·,u,v)≼2G_{uv}G, including all repeated physical labels. It uses the existing signed-field DSS covariance maximum for the lower order and the PSD current-averaged complement covariance for the upper order. An individual deleted domain need not obey the covariance order. Thus ||K_{uv}|_{E_1}||≤G_{uv}, and the source-span eigenvalue is −G_{uv}. The case G_{uv}=0 follows by positive-coupling component factorization or finite-coupling continuity.

Together with K_{uv}|_{E_0}=G_{uv}, an original unpinned covariance row≤q yields N₁≤(1+q)I and N₂=Σ_vP_{D_{v,2}}≤2(1+q)I. This is an application of the existing fourth-defect result, not a new fourth-cumulant theorem. Pins remove the symmetry used by this calculation, and no all-layer extension is proved.

The generic four-spin parity example is a valid limitation check: ν=2^(−4)(1+εσ₁σ₂σ₃σ₄), 0<ε≤1/6, has conditional influence row 3ε≤1/2 and zero distinct two-point covariances, yet K₁₂ on E₁ exchanges σ₃ and σ₄ with coefficient ε. It violates the actual ferromagnetic contraction input. It does not refute the desired Ising theorem or a possible Jackson estimate with a different influence majorant.

## 6. Reciprocal reversal and the signed Euler remainder

For ν†=1/(Z†ν) relative to counting measure and Jf=√Z† σ_[n]νf, direct summation proves unitarity. Orthogonality of f∈E_i(ν) means νf has no counting-Fourier coefficients below degree i. Multiplication by full parity complements supports, so Jf has degree≤n−i. Testing Jf against a lower ν†-monomial gives a counting-Fourier coefficient of f at degree>i and vanishes. Equal dimensions prove JE_i(ν)=E_{n−i}(ν†).

J commutes with every coordinate multiplier. Creation becomes reciprocal annihilation, preservation remains preservation, and JK_{uv}J^(−1)=−K_{vu}†. The top mixed layer therefore equals minus the reciprocal covariance; a two-point expectation would require zero means. On each two-value coordinate fiber J exchanges the original innovation line with the reciprocal constant line, and vice versa. Thus JH_vJ^(−1)=I−H_v† and JHJ^(−1)=nI−H†.

Reciprocal full-conditional probabilities are interchanged, so absolute TV influences and conditional variances are unchanged; reciprocity also commutes with pins after normalization. It does not preserve ferromagnetism and does not give a ferromagnetic pair representation for the reciprocal of a marginal. These exact identities cannot iterate the actual first-layer DSS theorem into all degrees.

Finally the raw Euler identity for f∈E_i and f=a_v+σ_vb_v gives
\[
\mathcal E(f)-i\|f\|^2=-\sum_vE[m_vb_vE(f\mid\sigma_{-v})].
\tag{RC7}
\]
The unweighted E[b_vE(f|σ_{−v})] vanishes by degree orthogonality, but insertion of m_v prevents that cancellation. The conditional expectation need not have bounded raw degree and the integrand is signed. RY retains this unresolved term correctly.

## 7. Field Hessian with every minimizing-coefficient term retained

Fix a highest-coefficient class p⁰+V_{i−1}, use the unnormalized field inner product 〈f,g〉_h=E_ν[e^(h·σ)fg], and let p_h minimize its norm. Full support makes the finite Gram inverses real analytic for finite h. Differentiating 〈p_h,r〉_h=0 for fixed lower r gives p'_v=−C_v*p_h. The derivative is lower degree because the highest coefficients were held fixed, not the entire minimizer.

Consequently F=||p_h||_h² satisfies

\[
F_u=\langle p_h,B_up_h\rangle_h,\qquad
F_{uv}=\langle p_h,M_uM_vp_h\rangle_h
-2\langle C_u^*p_h,C_v^*p_h\rangle_h.
\tag{RC8}
\]

Polarization subtracts both C_uC_v* and C_vC_u* from the degree-zero block of M_uM_v. The remaining operator is exactly K_{uv}+B_uB_v. It is self-adjoint since RC2 gives K_{uv}+B_uB_v=K_{vu}+B_vB_u. This distinction matters for mixed-sign pins. In particular F_vv=||p_h||²−2||C_v*p_h||²; convexity is not asserted.

For the normalized minimum N=F/Z, with m_u=∂_u log Z and G_h(u,v)=∂_{uv}log Z, differentiation of the quotient gives

\[
N_{uv}=\langle p_h,
\{K_{uv}+(B_u-m_uI)(B_v-m_vI)-G_h(u,v)I\}p_h\rangle_{\nu_h}.
\tag{RC9}
\]

The scalar normalization term is m_um_v−G_h(u,v), after expanding the preservation product. At degree zero K_{uv}=G_h(u,v)I and B_v=m_vI, so RC9 is zero, as a fixed constant's normalized minimum must be. Only at h=0 for a spin-flip base law do B=m=0, leaving K in F's Hessian and K−G in N's. HF's Loewner discussion belongs to this explicitly symmetric case; an individual K_{uv} need not otherwise be self-adjoint.

The polynomial p_h changes with h. Its square reweights the law by a polynomial, which need not be an Ising law with a linear external field. The ordinary DSS two-spin covariance theorem therefore cannot be applied to obtain an all-layer bound from RC8/9 without a new argument. HF makes no such assertion.

## 8. Limits, calibrations and final decision

All unconditional algebra holds for every finite full-support law, hence for any fixed observed Ising marginal and any fixed pins on its remaining coordinates. At a fixed finite observed set, finite energy preserves positive limiting atom probabilities; the finite raw Gram matrices, inverses and projections converge under the prescribed free-volume limit. This is not a uniform assertion while observation dimension or degree changes.

The available root-reviewed scripts only calibrate finite matrices: DF's drop frame, native's unpinned and pinned mixed commutators, and native's independent RY reciprocal/reordering check. Root read their full source and did not rerun them or certify interval bounds. Their exact original outputs and metadata can be archived with publication, but neither those outputs nor finite measured L_r values prove any uniform actual-model input. The RA manuscript's proof and its current-mixing review require no numerical check.

The four mathematical manuscripts are accepted within their stated scopes. In the actual retained class the known gap and conditional variance are available; the all-layer/all-allowed-pinning mixed-block budget with divergent reciprocal frame sum remains unproved. A full raw-degree approximation theorem, CP17, a positive actual fourth amplitude, fixed-power full field convergence and complete SCT remain open.
