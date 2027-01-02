# Exact Boolean Ward commutators and a vanishing smeared remainder

Written 2026-10-06. The signed spin-flip generator already constructed in the read-only [lattice Ward route](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md) acts correctly on a single spin, but is not a derivation of the hard-spin algebra. This note computes its exact commutator error and proves that its expectation on smooth spin-smear products tends to zero under explicit moment bounds in the target exponent interval. It also gives the associated exact adjoint-score consistency identity.

The result constrains which symmetry-breaking responses can arise from this construction. It does not prove their vanishing, construct a stress tensor, or supply the assumed scaling moment bounds. The raw contact score remains nontrivial in the translation quotient, as shown in [the companion calculation](contact-ward-stress-obstruction.md).

## 1. Finite Boolean differential calculus

On a finite spin space, write \(\sigma^x\) for a flip at \(x\), and define

\[
\partial_xF=\frac{F(\sigma)-F(\sigma^x)}{2\sigma_x}.
\]

This is the derivative of the unique multilinear representative of \(F\). It is independent of \(\sigma_x\), and \(\partial_x^2=0\). Derivatives at distinct sites commute. The exact product rule is

\[
\partial_x(FG)
=F\partial_xG+G\partial_xF
-2\sigma_x(\partial_xF)(\partial_xG).
\tag{1}
\]

For a real matrix \(A\), let

\[
L_AF=\sum_x(A\sigma)_x\partial_xF.
\tag{2}
\]

This is the inherited signed spin-flip operator, since its flip coefficient is
\(r_{A,x}=-\sigma_x(A\sigma)_x/2\). No positivity of that coefficient is asserted.

**Proposition 1.** With the commutator convention
\([L_A,L_B]=L_AL_B-L_BL_A\), put \(C=BA-AB\). Then, for every spin function,

\[
\boxed{[L_A,L_B]F=L_CF+\mathcal E_{A,B}F,}
\tag{3}
\]

where

\[
\boxed{
\mathcal E_{A,B}F
=-2\sum_{x\ne y}\sigma_x
\big[(A\sigma)_xB_{yx}-(B\sigma)_xA_{yx}\big]
\partial_x\partial_yF.
}
\tag{4}
\]

**Proof.** Apply (1) to
\(\partial_x[(B\sigma)_y\partial_yF]\). Its first term is
\(B_{yx}\partial_yF\); summing against \((A\sigma)_x\) gives \(L_{BA}F\).
Its ordinary second-derivative term is
\((A\sigma)_x(B\sigma)_y\partial_x\partial_yF\).
That term cancels after interchanging \(x,y\) in the opposite composition.
The remaining product-rule correction is precisely (4). Terms \(x=y\) have
\(\partial_x^2F=0\). This also fixes the order \(BA-AB\): evaluating the
commutator on one spin gives \((BA-AB)\sigma\). \(\square\)

The correction is generally nonzero on quadratic and higher observables. Replacing the Boolean derivative by a derivation would incorrectly omit it.

## 2. Exact consistency of the Gibbs scores

Let \(\mu\) be a strictly positive finite Ising law and let \(L_A^*\) denote the adjoint in \(L^2(\mu)\). Write

\[
q_x=\frac{\mu(\sigma^x)}{\mu(\sigma)},\qquad
W_A=L_A^*1.
\]

For any function \(G\),

\[
L_A^*G
=\sum_x\big[q_xr_{A,x}(\sigma^x)G(\sigma^x)
-r_{A,x}(\sigma)G(\sigma)\big].
\tag{5}
\]

Thus \(W_A\) is exactly the prior local Ward score and
\(\mathbb E[W_AF]=\mathbb E[L_AF]\). Taking the adjoint of (3) gives the pointwise identity

\[
\boxed{
L_B^*W_A-L_A^*W_B
=W_C+\mathcal E_{A,B}^*1.
}
\tag{6}
\]

The reversal of order under the adjoint is important. Equivalently define
\[
\widetilde L_AG
=\sum_xq_xr_{A,x}(\sigma^x)[G(\sigma^x)-G(\sigma)].
\]
Since \(L_A^*G=W_AG+\widetilde L_AG\), the products of scores cancel in (6), leaving

\[
\widetilde L_BW_A-\widetilde L_AW_B
=W_C+\mathcal E_{A,B}^*1.
\tag{7}
\]

This is a finite algebraic consistency condition for the signed response. No Ward score has been set equal to zero, and no separate limit of the large terms on the left is presumed.

## 3. The actual smooth lattice generators

Use physical mesh \(a\), the prescribed critical free Ising state on \(\mathbb Z^3\), and
\[
w_a=c\,a^{3-\Delta},\qquad
Y_j=\Phi_a(f_j)=w_a\sum_xf_j(ax)\sigma_x,\qquad
\frac12<\Delta<1.
\]

All tests and vector fields in this section are smooth with compact support. A sufficiently large finite free box contains their supports and their fixed-range neighborhoods; at each fixed \(a\), all identities pass to the specified infinite free state using local spin convergence.

For \(v\), use the same generator as the prior note:

\[
A_a(v)=K_a(v)+D_a(v),\qquad
K_a(v)=\frac12\sum_\mu(V_\mu D_{\mu,a}+D_{\mu,a}V_\mu),
\]
\[
D_a(v)_{xx}
=\left(\frac{\Delta}{3}-\frac12\right)\operatorname{div}v(ax).
\tag{8}
\]

Here \(D_{\mu,a}\) is the central difference matrix, and \(V_\mu\) multiplies by \(v_\mu(ax)\). The matrix \(K_a(v)\) is antisymmetric and nearest-neighbor, with entries
\[
K_a(v)_{x,x+e_\mu}
=\frac{v_\mu(ax)+v_\mu(a(x+e_\mu))}{4a}.
\]

The following local bounds will be used explicitly:

* Each row has a fixed number of nonzero entries, of magnitude \(O(a^{-1})\), and the diagonal is \(O(1)\).
* For a sampled smooth test \(h\), both \(K_a(v)^Th\) and its sampled first spatial derivatives are uniformly bounded. This follows directly from central differences of the smooth product \(vh\).
* If \(g_a\) is supported in a fixed compact set, uniformly bounded, and satisfies \(|g_a(x+e_\mu)-g_a(x)|\le Ca\), then
  \[
  \left|\sum_xg_a(x)\sigma_x(A_a(v)\sigma)_x\right|
  \le C a^{-3}
  \tag{9}
  \]
  for every spin configuration.

For (9), pair the antisymmetric entries:
\[
\sum_xg_x\sigma_x(K_a\sigma)_x
=\frac12\sum_{x,y}K_{a,xy}(g_x-g_y)\sigma_x\sigma_y.
\]
Each summand is \(O(1)\), and only \(O(a^{-3})\) bonds contribute. The diagonal has the same bound. This deterministic cancellation is stronger than estimating each site separately.

**Moment hypothesis.** For every fixed nonnegative smooth compactly supported \(h\) and every fixed even \(p\), assume
\[
\sup_{0<a\le a_0}\mathbb E|\Phi_a(h)|^p<\infty.
\tag{10}
\]
It is an additional normalization hypothesis, not an established critical exponent statement. Positivity of zero-field spin correlations bounds every even moment of a signed test dominated by \(h\) by that of \(h\). Hölder therefore gives uniform absolute moments for all lower-degree products needed below, including uniformly bounded smooth test families with a common compact envelope.

## 4. Vanishing of the Boolean commutator error

**Theorem 2.** Let \(A=A_a(v)\), \(B=A_a(w)\), and \(F_a=\prod_{j=1}^nY_j\). Under (10),

\[
\boxed{
|\mathbb E\,\mathcal E_{A,B}F_a|
\le C\left(a^{3-2\Delta}+a^{4-3\Delta}\right)
\longrightarrow0.
}
\tag{11}
\]

For \(n<2\) the error is zero; for \(n=2\) the second displayed term is unnecessary. Constants depend on the fixed tests, vector fields, moment order, and normalization constant.

**Proof.** For \(x\ne y\), the exact two-flip expansion gives

\[
\partial_x\partial_yF_a
=w_a^2\sum_{j\ne k}f_j(ax)f_k(ay)
\prod_{\ell\ne j,k}Y_\ell+\mathcal Q_{x,y}.
\tag{12}
\]

To specify the remainder without an unproved differentiation rule, sum over disjoint nonempty label sets \(I,J\subset\{1,\ldots,n\}\). The contribution of total size \(k=|I|+|J|\) is

\[
(-1)^k2^{k-2}w_a^k
\sigma_x^{|I|-1}\sigma_y^{|J|-1}
\prod_{j\in I}f_j(ax)\prod_{j\in J}f_j(ay)
\prod_{\ell\notin I\cup J}Y_\ell.
\tag{13}
\]

The size-two terms are (12); \(\mathcal Q\) comprises exactly the sizes \(k\ge3\).

Consider one ordered pair \(j,k\) in the first term. The \(B_{yx}\) sum in (4) gives
\[
\sum_{y\ne x}B_{yx}f_k(ay)=(K_a(w)^Tf_k)_x.
\]
The diagonal has been excluded. Hence its coefficient of \(\sigma_x(A\sigma)_x\) is the smooth discrete function
\[
g_a(x)=f_j(ax)(K_a(w)^Tf_k)_x.
\]
It meets the hypotheses of (9), uniformly in \(a\). The analogous term with \(A,B\) exchanged does also. The whole leading contribution is therefore a deterministic \(O(w_a^2a^{-3})=O(a^{3-2\Delta})\) coefficient times a lower smear product. Hypothesis (10) controls its expectation.

For each size \(k\ge3\) term, use the direct bound in (4). A nonzero off-diagonal matrix entry requires \(x,y\) to be neighbors. There are \(O(a^{-3})\) such pairs in the fixed support, the matrix coefficient in (4) is \(O(a^{-2})\), and the remaining spin factors are bounded by one. Its expected absolute contribution is at most
\[
Cw_a^ka^{-5}=C a^{k(3-\Delta)-5}.
\]
The smallest exponent occurs at \(k=3\), giving \(4-3\Delta>0\). There are finitely many label choices. This proves (11). \(\square\)

In particular the potentially divergent naive estimate \(a^{1-2\Delta}\) is avoided by an actual signed cancellation. It is the antisymmetric matrix pairing (9), after the column sum in (12), not a bound on unsigned microscopic terms.

## 5. Continuum-generator consistency, conditional on moments

Define the adjoint test action
\[
T_vf=-v\cdot\nabla f+
\left(\frac{\Delta}{3}-1\right)(\operatorname{div}v)f.
\]
Taylor expansion gives \(A_a(v)^Tf=T_vf+O(a^2)\), with the same estimate for finitely many derivatives of the smooth remainder.

Let \(u=[w,v]=(w\cdot\nabla)v-(v\cdot\nabla)w\), the reversed vector-field bracket matching the convention in (3). Then
\[
[T_v,T_w]=T_u.
\tag{14}
\]
The divergence identity used here is
\(\operatorname{div}[v,w]=v\cdot\nabla\operatorname{div}w-w\cdot\nabla\operatorname{div}v\).

For \(C_a=B_aA_a-A_aB_a\), the same Taylor expansion gives
\[
C_a^Tf=T_uf+O(a^2).
\tag{15}
\]
Applying a second difference operator to the first \(O(a^2)\) error is legitimate because that error is a sampled smooth family with uniformly \(O(a^2)\) derivatives; an arbitrary pointwise \(O(a^2)\) error would not suffice.

For completeness, the prior product estimate applies to \(L_{C_a}\) as well. The commutator of the two antisymmetric parts is antisymmetric and has range at most two. Its entries are \(O(a^{-1})\): freeze both smooth coefficient families at the starting point, where the scalar translation stencils commute; every remaining coefficient difference supplies a factor \(a\) against the naive \(a^{-2}\). The commutators with the smooth diagonals are symmetric, have fixed range, and are \(O(1)\), since each contains a nearest-neighbor difference of that diagonal. Pairing the antisymmetric part against a smooth coefficient as in (9), and bounding the symmetric part directly, gives \(O(a^{-3})\). For odd spin parity in the product expansion, summation against \(C_a^Tg=O(1)\) gives the same bound.

Thus the explicit finite-flip expansion yields
\[
\mathbb E[L_{C_a}F_a]
=\sum_j\mathbb E\!\left[
\Phi_a(T_uf_j)\prod_{\ell\ne j}\Phi_a(f_\ell)\right]
+O(a^{2-\Delta}+a^{3-2\Delta}).
\tag{16}
\]
Combining (3), (11), and (16) proves
\[
\boxed{
\mathbb E\big[[L_{A_a(v)},L_{A_a(w)}]F_a\big]
=\sum_j\mathbb E\!\left[
\Phi_a(T_{[w,v]}f_j)\prod_{\ell\ne j}\Phi_a(f_\ell)\right]
+O(a^{2-\Delta}+a^{3-2\Delta}+a^{4-3\Delta}).
}
\tag{17}
\]

The left side is interpreted as the expectation of the operator commutator applied to \(F_a\). If the stated spin moments converge, (17) identifies its limit with the corresponding continuum bracket action. Without those moment limits, the quantitative finite-mesh relation remains the assertion.

Likewise (6) has the inserted estimate
\[
\left|\mathbb E\!\left[
F_a(L_B^*W_A-L_A^*W_B-W_C)\right]\right|
\le C(a^{3-2\Delta}+a^{4-3\Delta}).
\tag{18}
\]
This controls the combined difference. It does not claim convergence or a bounded random-field norm for either composed score separately.

## 6. What consistency fails to decide

For conformal vector fields, suitable compact cutoffs may be chosen on a neighborhood of all probe supports and the required stencil neighborhoods. Equations (17)–(18) then give the relevant Lie-algebra consistency on those probes. Their signs and contacts arise from the actual spin algebra, rather than a postulated continuum action or stress tensor.

Nevertheless any collection of moments already has the differential identity (14). A nonzero symmetry-breaking functional can obey these same consistency equations. In particular the smooth similarity-invariant shape in [first-order-conformal-gap.md](first-order-conformal-gap.md) has a nonzero special-conformal derivative and does not violate the differential algebra. Consistency therefore does not remove the missing signed Ward insertion.

The local quartic obstruction and (18) also address different questions. The former excludes an exact fixed-local divergence representation of the raw density. The latter shows that its signed-generator algebra is compatible, after smooth smearing and stated moment control, with the continuum bracket. Neither implies that a separated stress operator exists, that its trace is improvable, or that the special-conformal score vanishes.

## 7. Exact finite verification

[check_boolean_ward_structure.py](../code/check_boolean_ward_structure.py) checks (3)–(6) with rational arithmetic on all sixteen spin configurations and all sixteen Walsh basis functions of a four-cycle. Its matrices include nonzero diagonals and antisymmetric off-diagonal parts. The remainder is explicitly nonzero for some tests, giving a negative control against omitting it. The same script verifies the companion seven-site contact polynomial and its orbit coefficients.

The retained report is [boolean-ward-structure-checks.json](../output/boolean-ward-structure-checks.json). Reproduce it from this unit with

    uv run --offline python code/check_boolean_ward_structure.py --output output/boolean-ward-structure-checks.json

The finite tests verify algebra and normalization, not the conditional continuum estimates. Those estimates are proved above from the stated moment hypothesis and deterministic smooth-coefficient bounds.
