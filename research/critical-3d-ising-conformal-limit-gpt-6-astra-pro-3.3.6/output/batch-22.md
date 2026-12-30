# Batch 22: actual positive-field current flow and exact finite-star OS vectors

Unit **Ising 3.3.6**, 2026-10-12 UTC. Both complete analytic manuscripts are adopted after separate complete nonauthor PASS reviews. The original non-Gaussian conformal scaling-limit proposition remains **OPEN**.

This batch continues [published B21](https://github.com/TheorySwampland/ising-model/commit/2b3be30e2139654fd5ad7ad4953d7534b76b66e0). Its two analytic manuscripts address the actual homogeneous magnetic response and a separate finite-source conformal interface:

* [TF: tilted complete-current flow](../work/batch22-tilted-current-flow.md), with its [complete nonauthor review](../msg/batch22-review-tilted-current-flow.md).
* [OS: exact finite-star OS vectors](../work/batch22-finite-star-os-bridge.md), with its [complete nonauthor review](../msg/batch22-review-finite-star-os.md).

The [intake and formation record](../input/batch22-intake.md) distinguishes previously proved inputs, new deductions, source-reading depth and review roles. B21's [actual publication and Forum receipt](../msg/publication-batch21.json) is retained.

## 1. The original problem and the narrower conclusions proved here

The model is still the specified zero-field critical nearest-neighbor free Ising state on the full cubic lattice. The target remains a fixed positive constant and an exponent strictly between one half and one giving a full-real-mesh limit of the prescribed spin field in tempered distributions, all real Schwartz mixed moments, non-Gaussianity, the complete stated OS package including clustering, smooth separated kernels, the exactly normalized Riesz two-point function, and full admissible Möbius covariance including special conformal transformations.

Neither manuscript constructs that limit. TF supplies an exact positive-field law and a quantitative representation of the response that must eventually be controlled. OS supplies exact reflected null vectors and an explicit uniform source budget within a credited finite star sector. The fixed normalization, positive non-Gaussian amplitude, full-law uniqueness and actual stress/virial construction remain obligations.

## 2. TF: the actual field-tilted complete-component law

For the original cubic model at \(0<\beta\le\beta_c\), let \(M_\beta(h)\) be the homogeneous magnetization, let
\(\Gamma_{\beta,h}(x,y)\) be its truncated two-point function, and put
\(\chi_\beta(h)=\sum_y\Gamma_{\beta,h}(0,y)\) and \(v_\beta(h)=1-M_\beta(h)^2\).
At every fixed \(h>0\), TF proves the following probability law:

\[
\nu_{\beta,h}(y,C)
=\frac{G_\beta(0,y)}{\chi_\beta(h)}
\,\mathbb P_\beta^{0\triangle y,\varnothing}(C_0=C)
\,R_{\beta,C}(h)^2.
\]

The source pair uses the original integer currents, their complete positive union and the whole root component, including positive even edge counts. Repeated physical labels use symmetric difference. The factor \(R_{\beta,C}(h)\) is HC's full homogeneous normalizer, including surviving exterior spins. At criticality the denominator is the finite positive-field \(\chi_{\beta_c}(h)\). No normalized zero-field critical susceptibility mixture is introduced.

Write the actual response lost outside a deterministic finite hole as

\[
d_C(z,h)=M_\beta(h)-m_{\beta,h}^{\setminus C}(z),\quad
D_C(h)=\sum_{z\notin C}d_C(z,h),\quad
Q_C(h)=\sum_{z\notin C}d_C(z,h)^2.
\]

TF7 applies P333's exact conditional-current likelihood identity CL17 to the two-atom conditional spin law. Its one-visit formula retains the exterior square \(d_C(z,h)^2\); summing the actual endpoint row gives

\[
\boxed{v_\beta(h)\,\mathbb E_{\nu_{\beta,h}}|C|
=\chi_\beta(h)+\mathbb E_{\nu_{\beta,h}}Q_C(h).}
\tag{B22.1}
\]

Differentiating the same complete normalizer yields the exact flow

\[
\boxed{
-\frac{d}{dh}\log\frac{\chi_\beta(h)}{v_\beta(h)}
=2\mathscr D_\beta(h),\qquad
\mathscr D_\beta(h)=
\mathbb E_{\nu_{\beta,h}}\left[
D_C(h)+\frac{M_\beta(h)}{v_\beta(h)}Q_C(h)
\right]\ge0.}
\tag{B22.2}
\]

In particular,
\(\mathbb E_\nu D_C\le\mathscr D_\beta\le\mathbb E_\nu D_C/v_\beta\).
The scalar concavity of \(\operatorname{arctanh}M_\beta\) is not claimed as a newly discovered general inequality. The concrete content is its exact exterior-response representation under this actual tilted current law, together with the paid infinite-volume passage.

### The positive-field limit has been proved

TF14–TF23 prove a common exponentially summable covariance-distance kernel on every compact positive-field interval, for the original graph, every finite hole and the incident-edge interpolation. They use full-normalizer component suppression; no monotonicity of truncated covariances under increasing bonds is presumed.

That kernel bounds the exterior infinite sums \(D_C,Q_C\), justifies the fixed-hole derivative and gives uniform endpoint/cardinality tails for every polynomial component weight needed in the proof. Translation-invariant tori then converge to the prescribed cubic state. Local convergence, the endpoint sums and the differentiated sums are each controlled explicitly. TF24–TF26 therefore hold in the original infinite model, including \(\beta=\beta_c\), at every positive field.

For \(\beta<\beta_c\), zero-field susceptibility is finite, and the exact zero-endpoint formula is

\[
I_\beta(h)=\int_0^h\mathscr D_\beta(t)\,dt,\qquad
\operatorname{arctanh}M_\beta(h)
=\chi_\beta(0)\int_0^h e^{-2I_\beta(t)}\,dt.
\tag{B22.3}
\]

At criticality only the finite \([\epsilon,h]\) identity is used. Known critical continuity and susceptibility divergence imply
\(\int_\epsilon^h\mathscr D_{\beta_c}(t)\,dt\to\infty\).
The positive-field endpoint also leaves each fixed ball as \(h\downarrow0\); this supplies no moving-scale thickness estimate. A critical infinite prefactor is never inserted in B22.3.

### The cost upper bound and the missing lower bound

Incident-edge interpolation and GKS/GHS give, uniformly over every deterministic finite \(C\),

\[
0\le F_{\beta,C}(h)-|C|\log\cosh h
\le J_C M_\beta(h)^2,\qquad J_C\le6\beta|C|.
\tag{B22.4}
\]

The actual surviving-site cost consequently satisfies

\[
\int_0^hD_C(t)\,dt
=F_{\beta,C}(h)-|C|P_\beta(h)
\le J_C M_\beta(h)^2.
\tag{B22.5}
\]

This fixed-hole identity does not permit exchanging the moving law \(\nu_{\beta,t}\) for the law at one terminal field.

For the original Gaussian source, set
\(\lambda_R=C_R/W_R\), \(q_R=C_R/W_R^2\),
\(\alpha=h\lambda_R=u\sqrt{q_R}\),
\(D=\chi_\beta(0)/\lambda_R\), and \(s=6(\beta_c-\beta)\lambda_R\).
Here \(\alpha\) is a field amplitude, distinct from the spatial mesh used below.
The thermal input is \(sD\ge1\).

Using only \(\mathscr D_\beta\ge0\) gives the upper certificate
\(U=\tanh(\alpha D)/\alpha\). If its MUI denominator is positive,
\[
\frac{U}{1-sU}\ge\frac1\alpha.
\tag{B22.6}
\]
Thus the sign alone cannot give a bounded transferred upper amplitude on the complete FC grid. This lower bound concerns a proposed upper certificate, not the physical magnetization.

Conversely, an actual estimate \(M_\beta(h)\le B\alpha<1\) would force every fixed budget level \(K>0\) to occur by
\[
\min(\tau_K,h)\le
\frac{e^{2K}\operatorname{arctanh}(B\alpha)}{\chi_\beta(0)},
\qquad
\tau_K=\inf\{t:I_\beta(t)\ge K\},
\]
and would require
\[
I_\beta(h)\ge
\left[\frac12\log
\frac{\alpha D}{\operatorname{arctanh}(B\alpha)}\right]_+.
\tag{B22.7}
\]
When \(\alpha\to0\) and \(D\to\infty\), this requires order-one budget by a relative time \(O(D^{-1})\) and a terminal budget at least \(\tfrac12\log D-\tfrac12\log B+o(1)\). These are necessary consequences of the stated actual response estimate. No independent lower bound on that moving exterior budget has been proved.

## 3. OS: the star residual is exactly null in the reflected space

For a native coordinate site or bond reflection \(\theta\), let the positive cylinder algebra use the strict positive halfspace. At a site \(x\),
\[
E_x=(\sigma_x-m_x)g_x,\qquad
m_x=\mathbb E(\sigma_x\mid\sigma_{x^c}),
\]
where \(g_x\) excludes the center spin. If the whole support of \(E_x\) is positive, then conditioning at \(x\) gives
\[
(F,E_x)_\theta=0
\quad\text{for every positive cylinder }F,\qquad
[E_x]_\theta=0.
\tag{B22.8}
\]
The zero pairing extends to every vector in the completed OS Hilbert space. The entire nearest-neighbor star must remain on that side of the plane. A center on the positive side by itself is insufficient.

P3310 has already classified the complete seven-point spin-even cubic-polar sector into six multiplets and proved its exact reduction to two bilinear translation differences plus one-site DLR residuals. OS12 records that credited \(2\)-by-\(6\) matrix \(M_\beta\). For arbitrary finite signed star-source profiles \(h_{\alpha i}\), transform them to \(p_i,q_i=M_\beta h_{\cdot i}\). Applying B22.8 to the exact source identity proves
\[
[V(h)]_\theta=[D(p,q)]_\theta
\tag{B22.9}
\]
at every fixed lattice spacing, without an exponent, moment bound or coefficient-size assumption.

This is a vector identity. Multiplying a null residual by the center spin can give a nonnull vector, since
\(\mathbb E[\sigma_x(\sigma_x-m_x)]=\mathbb E(1-m_x^2)>0\).
No multiplication-operator ideal or ordinary \(L^2\) vanishing is asserted.

### An explicit budget for all normalized OS states

Let all source centers lie in a translate of \(Q_R\), and let
\(\mathscr E(f)=\sum_{x,k}|f(x+e_k)-f(x)|^2\).
With \(B_L=\sum_{|z|_\infty\le L}G(z)^2\), the exact finite-source estimate is

\[
\boxed{
\|V(h)\|_\theta^2
\le30B_{2R+4}\sum_i[\mathscr E(p_i)+8\mathscr E(q_i)]
\le240B_{2R+4}\sum_i[\mathscr E(p_i)+\mathscr E(q_i)].
}
\tag{B22.10}
\]

OS19–OS26 retain all fifteen labelled bilinear shapes, their cross-covariances, arbitrary source signs, zero-sum centering and the actual support after summation by parts. The constant after the explicit matrix transformation is independent of \(\beta\).
Consequently the square root of B22.10 controls the supremum of the pairing over every OS state of norm at most one. These states need no ordinary \(L^2\) or higher-moment bound.

### Only the bubble part of the one-bump hypothesis is needed

Let \(b_a\in\mathbb R\setminus\{0\}\). Assume one fixed nonnegative smooth bump has bounded variance for
\(\Psi_a(f)=b_a\sum_x f(ax)\sigma_x\), on a prescribed mesh set accumulating at zero. P3310's same-mesh pair count and MMS dilation give
\(\chi(K/a)\le C_Ka^3/|b_a|^2\).
The actual three-dimensional real-space infrared bound gives, with both endpoint cases included,
\[
B_R\le C\sqrt{\chi(R)},\qquad
aB_{K/a}\le C_Ka^{5/2}/|b_a|.
\tag{B22.11}
\]

For the dimension-two smooth star source
\(\mathcal V_a(h)=a\sum_{x,i}h_i(ax)V_i^a(x)\), let \(K_a\) be the Euclidean norm of its two effective coefficients after \(M_{\beta_c}\). Then
\[
\|\mathcal V_a(h)\|_\theta
\le C_hK_a\,a^{5/4}/\sqrt{|b_a|}.
\tag{B22.12}
\]
The same bound is uniform on a fixed compact positive support and a bounded \(C^1\) test set.
Bounded \(K_a\) and \(a^{5/2}/|b_a|\to0\) suffice. The more precise condition is \(K_a^2a^{5/2}/|b_a|\to0\), or the direct source budget B22.10. Arbitrarily large coefficients in the kernel of \(M_{\beta_c}\) are exactly null at each fixed mesh.

For the target candidate \(b_a=c_\Phi a^{3-\Delta_\sigma}\), the conditional rate is
\(O(a^{(2\Delta_\sigma-1)/4})\).
The one-bump variance bound at an exponent in the required interval remains unproved. Because the DLR residual is exactly null in this pairing, the separate mixed-contact restriction \(|b_a|/a^2\to0\) and higher spin moments are not needed for this OS conclusion. Their roles in other overlapping-product or Ward statements are unchanged.

### The remaining virial approximation is explicit and unpaid

OS39–OS40 state a sufficient two-limit closure criterion. An independently constructed actual virial candidate must have positive-side star-source approximants whose transformed Dirichlet budgets vanish at each fixed approximation order, and the error must tend to zero in the same OS norm, uniformly over a bounded compactly supported test set. The one-bump condition pays the source budget for the stated sampled approximants. It does not construct the candidate, pay the approximation error or identify its current/Ward normalization.

Even if this criterion is met, a zero limiting vacuum vector becomes a zero local operator only with the appropriate reconstruction, domains, locality and separating-vacuum argument. This batch supplies none of those missing continuum identifications or full Möbius covariance.

## 4. Review, source and execution boundary

The author and review roles, exact final hashes and source pins are recorded in the [formation record](../input/batch22-intake.md). The two frozen mathematical bodies retain their historical author-candidate wording; final adoption is recorded by the completed review bodies and this report.

TF credits P333 CL17, P332 EFNR, P339 MUI and own B21 HC. It does not prove CL18's restricted-hit sign or infer association of current-membership events. OS credits P3310's finite algebra and normalization-to-bubble mechanism, P333's broader ordinary bilinear bounds and P335's distinct improved-energy reflected bounds. Its [source ledger](../input/batch22-os-source-ledger.md) states the exact primary and repository reading scopes.

The [TF checker](../check/batch22-tilted-current-flow-check.py) and its [result](../check/batch22-tilted-current-flow-check.json) contain 81 exact rational finite convention checks on three small graphs. Complete zero, positive-even and odd current sectors are summed without a current-count truncation. The checks cover normalizers, positive-field mass, repeated labels and the finite identities behind B22.1–B22.2. They do not establish an infinite-volume limit. OS uses analytic finite algebra and inequalities; no numerical enumeration is evidence for its scaling consequence.

The original Gaussian inverse-loss row, positive Binder amplitude, fixed pure-power normalization, full field law and all conformal conditions remain open. The next response estimate must give a genuine lower bound on the actual moving tilted exterior response. The next conformal estimate must construct and control the actual approximation error or a broader source sector, with its coefficient and support budgets retained.
