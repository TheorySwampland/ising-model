# Raising reordering, the first mixed layer, and reciprocal flag duality

2026-10-07. Ising 3.3.3, finite-Hilbert research note by audit_old_unit, with complete native recalculation and root review passed. This note proves a reduction from mixed raising commutators to the raw-degree projection frame, including measures with pins. It also proves the mixed bound on the first nonconstant layer of an actual **unpinned zero-field** ferromagnetic Ising marginal, by applying the already published paired-defect contraction. That contraction is inherited, not a new theorem here. No estimate uniform in all layers and all pins is obtained.

The single-coordinate range/coercivity input is the native-reflection branch's RA certificate. Both branches investigated mixed blocks; the reordering estimate, its varying-layer consequence, the first-layer application of the existing paired-defect theorem, and the reciprocal flag identity are written out here. Numerical calibrations are not premises. The native branch's separate Schur-field-Hessian calculation is not needed below.

## 1. Finite raw flag and exact algebra

Let \(\nu\) have full support on \(\{-1,1\}^n\), and use the real Hilbert space \(L^2(\nu)\). Set
\[
 V_i=\operatorname{span}\{\sigma_S:|S|\le i\},\qquad
 E_i=V_i\ominus V_{i-1},\qquad P_i=P_{E_i}.
 \tag{RY1}
\]
Put \(V_{-1}=0\) and \(E_i=0\) outside \(0\le i\le n\). Multiplication \(M_v f=\sigma_vf\) is a commuting self-adjoint involution. Its flag matrix is tridiagonal: \(M_vV_i\subset V_{i+1}\), and self-adjointness gives the lower bandwidth. Define
\[
 C_v=\sum_{i=1}^nP_iM_vP_{i-1},\quad
 B_v=\sum_{i=0}^nP_iM_vP_i,\quad
 A_{v,i}=P_iM_vP_{i-1}.
 \tag{RY2}
\]
Thus \(M_v=C_v+C_v^*+B_v\); \(C_v\) raises one layer, while \(B_v\) preserves each layer.
The degree \(+2,+1,0\) blocks of \(M_v^2=I\) respectively give
\[
 C_v^2=0,\qquad C_vB_v+B_vC_v=0,\qquad
 C_v^*C_v+C_vC_v^*+B_v^2=I.
 \tag{RY3}
\]
The same blocks of \([M_u,M_v]=0\) for \(u\ne v\) give
\[
 [C_u,C_v]=0,\quad [C_u,B_v]+[B_u,C_v]=0,\quad
 [C_u,C_v^*]+[C_u^*,C_v]+[B_u,B_v]=0.
 \tag{RY4}
\]
These identities hold with nonzero means and arbitrary pins. They are not canonical anticommutation relations between different coordinates.

Define the degree-preserving mixed block
\[
 K_{uv}=[C_u^*,C_v]=C_u^*C_v-C_vC_u^*.
 \tag{RY5}
\]
Then
\[
 K_{uv}^*=K_{vu},\qquad K_{uv}-K_{vu}=-[B_u,B_v],
 \qquad K_{vv}=I-B_v^2-2C_vC_v^*\preceq I.
 \tag{RY6}
\]
Thus the matrix \((K_{uv}|_{E_r})_{uv}\) is self-adjoint on \(\bigoplus_vE_r\), even when individual off-diagonal blocks are not self-adjoint. The upper bound for \(K_{vv}\) costs no sum of the \(B_v^2\). No separate estimate on \(\|B_v\|\) is needed in the reordering step.

If \(\nu\) is invariant under global spin flip, \(E_i\) has parity \((-1)^i\): its opposite-parity part has degree at most \(i-1\), and orthogonality removes it. Consequently
\[
 B_v=0,\qquad K_{uv}=K_{vu}=K_{uv}^*,\qquad
 C_v^*C_v+C_vC_v^*=I.
 \tag{RY7}
\]
This simplification need not survive a pin. Its later uses explicitly require an unpinned spin-flip symmetric law.

## 2. Sufficient off-diagonal block bound

Suppose nonnegative numbers \(L_r\), \(0\le r<n\), satisfy
\[
 \boxed{\quad
 \sum_{u\ne v}\langle h_u,K_{uv}h_v\rangle
 \le L_r\sum_v\|h_v\|^2
 \quad ((h_v)\in\bigoplus_vE_r).
 \quad}
 \tag{RY8}
\]
This is an additional hypothesis, not a conclusion established here from Dobrushin contraction. A sufficient condition is a symmetric nonnegative scalar matrix, zero on its diagonal, such that
\[
 \|K_{uv}|_{E_r}\|\le\ell_{uv}^{(r)},\qquad
 \max_u\sum_{v\ne u}\ell_{uv}^{(r)}\le L_r.
 \tag{RY9}
\]
Indeed each absolute summand is at most \(\ell_{uv}^{(r)}\|h_u\|\|h_v\|\), and \(2ab\le a^2+b^2\) proves RY8. Only the upper block bound is used below.

Put
\[
 N_i=\sum_vA_{v,i}A_{v,i}^*\text{ on }E_i,\qquad
 N_0=0,\qquad a_i=\sum_{r=0}^{i-1}(1+L_r).
 \tag{RY10}
\]
Then
\[
 \boxed{\qquad N_i\preceq a_i I_{E_i}\quad(1\le i\le n).\qquad}
 \tag{RY11}
\]
To prove this, define \(\mathcal A_r:\bigoplus_vE_r\to E_{r+1}\) by
\(\mathcal A_r(h)=\sum_vC_vh_v\).
Its Gram blocks are \(C_u^*C_v\), and \(\mathcal A_r\mathcal A_r^*=N_{r+1}\).
Using RY5,
\[
 \|\mathcal A_rh\|^2
 =\sum_{u,v}\langle h_u,C_vC_u^*h_v\rangle
   +\sum_{u,v}\langle h_u,K_{uv}h_v\rangle.
 \tag{RY12}
\]
The first sum is real and obeys
\[
 \begin{split}
 \sum_{u,v}\langle C_v^*h_u,C_u^*h_v\rangle
 &\le\tfrac12\sum_{u,v}
       (\|C_v^*h_u\|^2+\|C_u^*h_v\|^2)\\
 &=\sum_u\langle h_u,N_rh_u\rangle.
 \end{split}
 \tag{RY13}
\]
For \(r=0\) this sum is zero. The diagonal of the second sum is bounded by \(\sum_v\|h_v\|^2\) using RY6, and its off-diagonal part by RY8. Hence
\[
 \|N_{r+1}\|=\|\mathcal A_r^*\mathcal A_r\|
 \le \|N_r\|+1+L_r.
 \tag{RY14}
\]
Induction proves RY11. No positivity of the reordered sum, simultaneous diagonalization, or raw-degree preservation by the heat-bath generator was used.

## 3. Actual frame and varying layer bounds

Let
\[
 D_{v,i}=(V_{i-1}+M_vV_{i-1})\cap E_i.
 \tag{RY15}
\]
The RA certificate proves \(\operatorname{range}A_{v,i}=D_{v,i}\) and \(\ker A_{v,i}=D_{v,i-1}\). If every one-site conditional variance is at least \(c_0>0\), it also proves
\[
 c_0P_{D_{v,i}}\preceq A_{v,i}A_{v,i}^*
 \preceq P_{D_{v,i}}.
 \tag{RY16}
\]
For a spin-flip symmetric law the middle operator equals \(P_{D_{v,i}}\) exactly. These single-coordinate facts do not themselves bound the coordinate sum.
Combining RY11 and RY16 gives
\[
 \sum_vP_{D_{v,i}}\preceq d_i I,\qquad
 d_i=c_0^{-1}\sum_{r=0}^{i-1}(1+L_r).
 \tag{RY17}
\]

Consider a class closed under pins, and assume the same \(c_0\), the same sequence \(L_r\), and a rate-one-per-site heat-bath gap \(g_0>0\) apply to every member. The DU restriction identity and induction then give the full-form statement
\[
 \mathcal E_\nu(f)\ge\sum_{i=1}^n\lambda_i\|P_if\|^2,\qquad
 \lambda_i=g_0\sum_{j=1}^id_j^{-1}.
 \tag{RY18}
\]
Indeed the averaged conditional induction has coefficient
\((n\lambda_i-d_i\Delta\lambda_i)/(n-1)\).
Combine it with the gap with weights \((n-1)/n\) and \(1/n\). Since \(d_i\Delta\lambda_i=g_0\), the coefficient becomes exactly \(\lambda_i\). The base case uses \(d_1\ge1\), which follows from \(c_0\le1\), \(L_r\ge0\).

The optional product version, for \(0<a<1\) and \(b=1-a\), uses
\[
 d_i\Delta\lambda_i=b\lambda_i+ag_0,\qquad
 \lambda_i=\frac{ag_0}{b}
  \left(\prod_{j=1}^i\frac{d_j}{d_j-b}-1\right).
 \tag{RY19}
\]
All denominators are positive. Combining conditional induction with the gap with weights \((n-1)/(n-1+a)\), \(a/(n-1+a)\) proves the same full form. Both versions have \(\lambda_i\to\infty\) precisely when
\[
 \sum_{i\ge1}d_i^{-1}=\infty.
 \tag{RY20}
\]
For the product, use \(b/d_i\le-\log(1-b/d_i)\le b/((1-b)d_i)\).
Both give \(\|Q_kf\|^2\le\lambda_{k+1}^{-1}\mathcal E_\nu(f)\), with \(Q_k=I-P_{V_k}\).

Thus a uniformly bounded \(L_r\) would give the DU power tail. Even \(L_r\le C\log(r+2)\), uniform under all pins, would suffice: then \(d_i\le C'i\log(i+2)\) and RY18 grows at least as \(\log\log i\). Merely having \(d_i\le Ci^{1+\varepsilon}\) does not establish the required reciprocal-series divergence. No bound with sufficient divergence has been proved here for the actual class.

For the CR-retained actual Ising marginals the known constants are \(g_0=1-q\), \(c_0=1-q^2\), \(q\le1/2\), including further pins within the original retained set. The missing input is RY8 with a suitable sequence uniform in degree, dimension and those pins. An unpinned estimate alone cannot be inserted into RY18.

## 4. Actual first-layer bound from the existing paired defect

Now let \(\nu\) be an unpinned zero-field ferromagnetic pair-Ising law, or its marginal on finitely many observed spins. Write \(G_{uv}=E[\sigma_u\sigma_v]\). On \(E_0\), \(K_{uv}=G_{uv}\) for \(u\ne v\).
For arbitrary real spin-linear \(h,k\in E_1\), the absence of a same-layer block gives
\[
 \begin{split}
 \langle h,K_{uv}k\rangle
 &=E[\sigma_u\sigma_vhk]
     -E[\sigma_uh]E[\sigma_vk]-E[\sigma_vh]E[\sigma_uk]\\
 &=G_{uv}\langle h,k\rangle+
       \kappa_4(h,k,\sigma_u,\sigma_v).
 \end{split}
 \tag{RY21}
\]
The first subtraction is from \(\langle C_uh,C_vk\rangle\); the second from \(\langle C_v^*h,C_u^*k\rangle\). Repeated labels in \(h,k\) cause no exception.

The already published own work/paired-defect-contraction.md, Theorem 1 (3), proves
\[
 0\preceq-\kappa_4(\,\cdot,\cdot,\sigma_u,\sigma_v)
 \preceq 2G_{uv}G.
 \tag{RY22}
\]
For \(G_{uv}>0\), its proof writes
\(-\kappa_4/(2G_{uv})=G-E^{\varnothing,uv}G_{V\setminus C_u}\).
The lower order comes from the previously credited arbitrary-field DSS covariance maximum; the upper order follows because the averaged free covariance of the complement is PSD. This is an averaged deletion order, not a pointwise deletion order. If \(G_{uv}=0\), component factorization gives a zero cumulant slice; continuity from positive couplings gives the same conclusion.

RY21–22 imply
\[
 \boxed{\quad
 -G_{uv}I_{E_1}\preceq K_{uv}|_{E_1}\preceq G_{uv}I_{E_1},
 \qquad \|K_{uv}|_{E_1}\|\le G_{uv}.
 \quad}
 \tag{RY23}
\]
The source span \(\operatorname{span}(\sigma_u,\sigma_v)\) has eigenvalue \(-G_{uv}\), by the source-row identity in the same old note. This is a new use of that theorem in the raw flag, not a new four-point contraction theorem.
If the unpinned observed set satisfies \(\sup_u\sum_{v\ne u}G_{uv}\le q\), RY9 holds for \(r=0,1\) with \(L_r=q\), so
\[
 N_1\preceq(1+q)I,\qquad
 N_2=\sum_vP_{D_{v,2}}\preceq2(1+q)I.
 \tag{RY24}
\]
These hold in every finite outer graph satisfying the row bound, and for each fixed observed set after the free-volume limit. They do not give RY23 for \(r\ge2\) or for a law after nonzero pins.

As a negative check, the four-spin law
\(\nu(\sigma)=2^{-4}(1+\varepsilon\sigma_1\sigma_2\sigma_3\sigma_4)\), \(0<\varepsilon\le1/6\), is full-support and spin-flip symmetric. Its influence per other site is \(\varepsilon\), hence its row is \(3\varepsilon\le1/2\), but \(G_{uv}=0\) for distinct sites. Its \(E_1\) basis is \(\sigma_1,\ldots,\sigma_4\), and RY21 gives
\[
 K_{12}|_{E_1}
 =\varepsilon\bigl(|\sigma_3\rangle\langle\sigma_4|
                  +|\sigma_4\rangle\langle\sigma_3|\bigr).
 \tag{RY25}
\]
It is not an actual ferromagnetic pair-Ising marginal satisfying RY22. It only prevents replacing the actual contraction input with unconditioned pair correlations for arbitrary weakly dependent laws. It is not a counterexample to a Dobrushin Jackson inequality or to the original Ising task.

## 5. Reciprocal-measure duality of the whole flag

For any full-support probability law \(\nu\), with densities relative to counting measure, define
\[
 Z^\dagger=\sum_\sigma\nu(\sigma)^{-1},\quad
 \nu^\dagger(\sigma)=\frac1{Z^\dagger\nu(\sigma)},\quad
 (Jf)(\sigma)=\sqrt{Z^\dagger}\,
     \sigma_{[n]}\nu(\sigma)f(\sigma).
 \tag{RY26}
\]
Direct summation proves that \(J:L^2(\nu)\to L^2(\nu^\dagger)\) is unitary and commutes with every \(M_v\). In fact
\[
 \boxed{\qquad J E_i(\nu)=E_{n-i}(\nu^\dagger).\qquad}
 \tag{RY27}
\]
For \(f\in E_i(\nu)\), the counting-measure Fourier coefficients of \(\nu f\) of degrees below \(i\) vanish. Multiplication by \(\sigma_{[n]}\) complements each monomial support, so \(Jf\) has raw degree at most \(n-i\). For \(|S|<n-i\),
\[
 \langle Jf,\sigma_S\rangle_{\nu^\dagger}
 =(Z^\dagger)^{-1/2}\sum_\sigma
       f(\sigma)\sigma_{[n]\setminus S}=0,
\]
since the last monomial has degree greater than \(i\), \(f\) has degree at most \(i\), and the sum is with respect to counting measure. Equality of dimensions proves RY27.
Using dagger on operators for the reciprocal law,
\[
 JC_vJ^{-1}=(C_v^\dagger)^*,\qquad
 JB_vJ^{-1}=B_v^\dagger,\qquad
 JK_{uv}J^{-1}=-K_{vu}^\dagger.
 \tag{RY28}
\]
Thus the top-layer \(K_{uv}\), \(u\ne v\), is the scalar
\(-\operatorname{Cov}_{\nu^\dagger}(\sigma_u,\sigma_v)\).
Only with spin-flip symmetry can this be written as \(-G_{uv}^\dagger\).

Let \(H_{\nu,v}=I-E_\nu[\cdot\mid\sigma_{-v}]\). On each two-point fiber the \(\nu\)-innovation condition
\(\nu(+,y)f(+,y)+\nu(-,y)f(-,y)=0\)
is sent by \(J\) to a function constant in \(\sigma_v\). Conversely a function constant in \(\sigma_v\) is sent to a \(\nu^\dagger\)-innovation. These are orthogonal complementary subspaces, hence
\[
 JH_{\nu,v}J^{-1}=I-H_{\nu^\dagger,v},\qquad
 JH_\nu J^{-1}=nI-H_{\nu^\dagger}.
 \tag{RY29}
\]
This is a finite heat-bath spectral duality, not raw-degree preservation.

The reciprocal conditional mean is \(-m_v\); therefore absolute one-site TV influences and conditional variances are unchanged. Reciprocity also commutes with pinning, after normalization. Thus the class specified solely by all-pinned Dobrushin and conditional-variance bounds is closed under reciprocity. Ferromagnetism is not preserved: for a fully observed pair-Ising law it reverses couplings. No pair-Ising representation is asserted for the reciprocal of a marginal. Consequently these identities do not extend the actual ferromagnetic first-layer estimate to all layers and have not supplied RY8.

## 6. Exact remainder in the Euler argument

For \(f\in E_i\), write \(f=a_v+\sigma_vb_v\), where \(a_v,b_v\) are independent of \(\sigma_v\), \(b_v=\partial_vf\) has degree at most \(i-1\), and \(m_v=E[\sigma_v\mid\sigma_{-v}]\).
The raw Euler operator \(H_0=\sum_v\sigma_v\partial_v\) satisfies \(H_0f-if\in V_{i-1}\), so \(\langle f,H_0f\rangle=i\|f\|^2\).
Putting \(h_v=E[f\mid\sigma_{-v}]=a_v+m_vb_v\), one obtains
\[
 \begin{split}
 i\|f\|^2&=\sum_vE[b_v^2+m_va_vb_v],\\
 \mathcal E_\nu(f)&=\sum_vE[(1-m_v^2)b_v^2],\\
 \mathcal E_\nu(f)-i\|f\|^2
     &=-\sum_vE[m_vb_vh_v],\qquad E[b_vh_v]=0.
 \end{split}
 \tag{RY30}
\]
The last orthogonality follows from \(E[b_vh_v]=E[b_vf]\), \(b_v\in V_{i-1}\). It does not remove the term containing \(m_v\). In a marginal \(h_v\) need not have raw degree at most \(i\), and \(b_vh_v\) is signed. Neither the ordinary Dobrushin gap nor a positive-source DSS inequality has been shown here to control this sum by a suitable multiple of \(i\|f\|^2\).

## 7. Reading record and scope

1. Native single-coordinate-raising-certificate.md, all 165 lines reread: 9,130 bytes, SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c, Git blob 69a97935846aab190f7358c29a066ba088aaea87. RY15–17 use RA5, RA8, RA17; the local algebra is also derived above.
2. Own frozen down-up-flag-reduction.md, all 260 lines reread: 16,999 bytes, SHA256 2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5, blob 27bf161e1f034decd3925161021e6002cad9a15a. RY18–20 use exact DU12–13 with their all-pins hypotheses. Its source table records CR and the first-order gap; no new primary theorem is imported.
3. Own published work/paired-defect-contraction.md, all 189 lines reread: 12,771 bytes, SHA256 081428341cc4d66bddffe11aa16f2b7fb2da3460b8f6b6119f2f93bf8df9bdff, blob 78faee3e63f61f4980f6e46d02acffaf2da3bc57. Only finite Theorem 1 (3), the source-row identity and fixed-finite-probe free-volume passage are used. Its conditional conformal section is not an input. Existing review work/review-paired-defect-contraction.md: 12,625 bytes, SHA256 1a07937185570031d2526c199de83d76e5541f0e905d17242b237cfe54b9834e, blob 8c3117c61dcdb16349fb5d7c7d8179468a0fde26. No fresh full dependency audit of that review is claimed here.
4. The inherited covariance-maximum attribution is to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/field-curvature-and-pinning-budget.md, commit 34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3, blob 1a6895ed4bce411138b7625a74f3c589c77fe08c, ultimately the original arbitrary-field DSS theorem. That complete historical source chain is not reread here. Its finite contraction is reused with this attribution.

All unconditional outputs are finite identities or the specific unpinned first-layer application RY23–24. Fixed finite observed sets pass to free-volume limits: finite energy preserves positive probabilities, and the finite Gram matrices and inverses converge. No uniform all-degree/all-pin commutator estimate, posterior degree tail, fixed macroscopic observation sufficiency, strict fourth amplitude, fixed-power full limit, or special conformal covariance is proved. RY8 and RY20 identify a sufficient input for the genuine Dirichlet Schur problem; the actual estimate remains open.


## Adoption record

The frozen author is 16,266 bytes / 287 lines, SHA256 b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7, Git blob af4189eb18131f8afc080ee3d5d43c4a230fc33a. [Complete review](review-raising-reordering-reduction.md) and [root chain review](review-raw-degree-operator-chain.md) are attached. Adoption changes only opening status and this provenance record; all displayed mathematical statements, proofs, hypotheses and limits are unchanged. No mandatory mathematical correction was found.

The [source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) record exact author/reviewer identities, participation and actual reading scope. All-layer/all-allowed-pinning frame control, a full posterior tail, CP17 and the original non-Gaussian conformal limit remain open.
